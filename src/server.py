from flask import Flask, jsonify, render_template, request

from src.workflow import process_expense

app = Flask(__name__)


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/health")
def health():
    return jsonify({"status": "healthy", "service": "expense-approval-routing"})


@app.post("/api/expenses")
def submit_expense():
    expense = request.get_json(silent=True)
    if not isinstance(expense, dict):
        return jsonify({"status": "REJECTED", "errors": ["Request body must be a JSON object."]}), 400
    result = process_expense(expense)
    if result.get("status") == "REJECTED":
        return jsonify(result), 400
    if result.get("status") == "ERROR":
        return jsonify(result), 502
    return jsonify({"status": "SUCCESS", **result}), 200


if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)), debug=False)
