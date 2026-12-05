from fastapi import FastAPI, HTTPException
import json
from pathlib import Path

app = FastAPI()

BASE_DIR=Path(__file__).resolve().parent
PRODUCTS_FILE=BASE_DIR/"products.json"

def load_products():
    with PRODUCTS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)
    
@app.get("/")
def home():
    return {"message": "Сервер работает"}

@app.get("/products")
def get_products():
    return load_products()

@app.get("/products/search")
def search_products(name:str):
    products = load_products()
    result = []
    for product in products:
        if name.lower() in product["title"].lower():
            result.append(product)
    return result        

@app.get("/products/{id}")
def get_productsID(id:int):
    products = load_products()

    for product in products:
        if product["id"] == id:
            return product

    raise HTTPException(
        status_code = 404,
        detail = "Товар не найден")