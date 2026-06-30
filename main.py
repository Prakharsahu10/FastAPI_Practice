from fastapi import FastAPI

from models import Product

app = FastAPI()

@app.get("/")
def greet():
    return "Hello, World!"

products = [
    Product(id=1, name="phone", description="budget phone", price=10.99, quantity=100),
    Product(id=2, name="laptop", description="gaming laptop", price=999.99, quantity=50),
    Product(id=3, name="headphones", description="noise-cancelling headphones", price=199.99, quantity=200),
    Product(id=4, name="monitor", description="4K monitor", price=299.99, quantity=75)
]

@app.get("/products")
def get_all_products():
    return products

@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return product
        
    return {"error": "Product not found"}

@app.post("/product")
def add_product(product: Product):
    products.append(product)
    return product

@app.put("/product/{id}")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return product
        
    return {"error": "Product not found"}

@app.delete("/product/{id}")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            deleted_product = products.pop(i)
            return deleted_product
        
    return {"error": "Product not found"}
