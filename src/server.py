import os

from flask import Flask, jsonify, render_template, request

from src.workflow import process_expense

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.get("/")
def home():
    """Serve the public expense submission dashboard."""
    return render_template("index.html")


@app.get("/health")
def health():
    """Health endpoint used by the hosting platform."""
    return jsonify({
        "status": "healthy",
        "service": "expense-approval-routing"
    }), 200


@app.post("/api/expenses")
def submit_expense():
    """Accept a JSON expense and run the existing Python workflow."""
    expense = request.get_json(silent=True)

    if not isinstance(expense, dict):
        return jsonify({
            "status": "REJECTED",
            "errors": ["Request body must be a JSON object."]
        }), 400

    result = process_expense(expense)
    workflow_status = result.get("status")

    if workflow_status == "REJECTED":
        return jsonify(result), 400

    if workflow_status == "ERROR":
        return jsonify(result), 502

    return jsonify({
        "status": "SUCCESS",
        **result
    }), 200


@app.errorhandler(413)
def request_too_large(_error):
    message = "Request is too large. Submit a smaller expense record."
    if request.path.startswith("/api/"):
        return jsonify({"status": "REJECTED", "errors": [message]}), 413
    return message, 413


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", "8000")),
        debug=False
    )
