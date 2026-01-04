from flask import Flask, request, jsonify, abort
from flask_cors import CORS
from db_util import Doners

app = Flask(__name__)
CORS(app)
db = Doners()

@app.get("/doners")
def list_doners():
    return jsonify(db.list_doners())

@app.post("/doners")
def create_doner():
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    meat = data.get("meat")
    price = data.get("price")
    ketchup = data.get("ketchup", 1)

    if not name or not meat or price is None:
        abort(400, "missing data")
    try:
        price = int(price)
    except:
        abort(400, "price must be a number")

    db.create_doner(name, meat, price, ketchup)
    return "", 201

@app.put("/doners/<int:i>")
def update_doner(i):
    data = request.get_json(silent=True) or {}
    ok = db.update_doner(
        i,
        name=data.get("name"),
        meat=data.get("meat"),
        price=data.get("price"),
        ketchup=data.get("ketchup"),
    )
    if not ok:
        abort(404)
    return ""

@app.delete("/doners/<int:i>")
def delete_doner(i):
    db.delete_doner(i)
    return "", 204

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)


