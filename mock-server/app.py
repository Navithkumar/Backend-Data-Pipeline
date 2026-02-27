import json
from flask import Flask, jsonify, request, abort
from pathlib import Path

app = Flask(__name__)

DATA_FILE = Path("data/customers.json")

def load_data():
    with open(DATA_FILE) as f:
        return json.load(f)

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/customers")
def customers():
    page = int(request.args.get("page", 1))
    limit = int(request.args.get("limit", 10))

    data = load_data()
    total = len(data)

    start = (page - 1) * limit
    end = start + limit

    return jsonify({
        "data": data[start:end],
        "total": total,
        "page": page,
        "limit": limit
    })

@app.get("/api/customers/<customer_id>")
def single(customer_id):
    data = load_data()
    for c in data:
        if c["customer_id"] == customer_id:
            return c
    abort(404)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)