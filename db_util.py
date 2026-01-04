import sqlite3

class Doners:
    def __init__(self, db="doner.db"):
        self.db = db

    def run(self, q, args=(), one=False):
        with sqlite3.connect(self.db) as c:
            cur = c.cursor()
            cur.execute(q, args)
            c.commit()
            r = cur.fetchall()
            return r[0] if one and r else r

    def create_doner(self, name, meat, price, ketchup=1):
        self.run(
            "INSERT INTO doners(name, meat, price, ketchup) VALUES(?,?,?,?)",
            (name, meat, price, ketchup)
        )

    def list_doners(self):
        return self.run("SELECT * FROM doners")

    def update_doner(self, id, name=None, meat=None, price=None, ketchup=None):
        d = {"name": name, "meat": meat, "price": price, "ketchup": ketchup}
        f = [f"{k}=?" for k, v in d.items() if v is not None]
        v = [v for v in d.values() if v is not None]
        if not f: return False
        self.run(f"UPDATE doners SET {','.join(f)} WHERE id=?", (*v, id))
        return True

    def delete_doner(self, id):
        self.run("DELETE FROM doners WHERE id=?", (id,))
        return True

    def create_customer(self, name, doner_id):
        self.run("INSERT INTO customers(name, doner_id) VALUES(?,?)", (name, doner_id))

    def list_customers(self):
        return self.run("SELECT * FROM customers")

    def update_customer(self, id, name=None, doner_id=None):
        d = {"name": name, "doner_id": doner_id}
        f = [f"{k}=?" for k, v in d.items() if v is not None]
        v = [v for v in d.values() if v is not None]
        if not f: return False
        self.run(f"UPDATE customers SET {','.join(f)} WHERE id=?", (*v, id))
        return True

    def delete_customer(self, id):
        self.run("DELETE FROM customers WHERE id=?", (id,))
        return True

