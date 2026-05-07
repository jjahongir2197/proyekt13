from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import time

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cache_real.db'
db = SQLAlchemy(app)

cache = {}

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Float)

def get_product(product_id):
    cache_key = f"product:{product_id}"

    if cache_key in cache:
        print("FROM CACHE")
        return cache[cache_key]

    print("FROM DATABASE")

    product = Product.query.get(product_id)

    data = {
        "id": product.id,
        "name": product.name,
        "price": product.price
    }

    cache[cache_key] = data

    return data

with app.app_context():
    db.create_all()

    p1 = Product(name="Laptop", price=1200)

    db.session.add(p1)
    db.session.commit()

    print(get_product(1))
    print(get_product(1))
