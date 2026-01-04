from flask import Flask, request, jsonify, abort
from flask_cors import CORS
from db_util import Doners

app = Flask(__name__)
CORS(app)
db = Doners()

@app.get("/customers")
def list_customers():
    return jsonify(db.list_customers())

@app.post("/customers")
def create_customer():
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    doner_id = data.get("doner_id")

    if not name or not doner_id:
        abort(400, "missing data")

    db.create_customer(name, doner_id)
    return "", 201

@app.put("/customers/<int:i>")
def update_customer(i):
    data = request.get_json(silent=True) or {}
    ok = db.update_customer(i, name=data.get("name"), doner_id=data.get("doner_id"))
    if not ok:
        abort(404)
    return ""

@app.delete("/customers/<int:i>")
def delete_customer(i):
    db.delete_customer(i)
    return "", 204

if __name__ == "__main__":
    app.run(port=5001, debug=True)

