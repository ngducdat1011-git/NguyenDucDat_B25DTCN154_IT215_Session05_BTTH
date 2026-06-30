from fastapi import FastAPI
from pydantic import BaseModel
 
app = FastAPI()

products = [

    {"id": 1, "name": "Keyboard", "price": 500000},

    {"id": 2, "name": "Mouse", "price": 300000}

]

class Product(BaseModel):
    name : str
    price : float

@app.post('/products', status_code=201)
async def create_product(product: Product):
    if product.name == "":
        return {
            "detail": "Tên không được để trống"
        }
    if product.price <= 0:
        return {"detail": "Gía sản phẩm phải lớn hơn 0"}
    
    new_product = {
        "id" : len(product) + 1,
        "name" : product.name,
        "price" :product.price
    }
    
    products.append(new_product)
    return new_product

@app.get('/products')
async def get_products():
    return products

@app.delete('/products/{product_id}')
async def delete_product(product_id : int):
    for product in products:
        if product["id"] == product_id:
            products.remove(product)
            return {"message": "Xóa sản phẩm thành công"}
    return {
        "detail":"Product not found"
    }
