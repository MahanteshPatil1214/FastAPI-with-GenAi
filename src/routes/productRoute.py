from fastapi import APIRouter, HTTPException
from src.utils.utils import getAllProducts,createProduct
from src.dtos.productSchema import CreateProduct

productRoute = APIRouter()

@productRoute.get("/")
def getALLProducts(id:int=None):
    allProducts = getAllProducts()
    if not id :
       return allProducts

    
    for product in allProducts:
            if product["id"] == id:
                return product
    return HTTPException(status_code=404, detail=f"Product not found for {id}")
    
    

@productRoute.get("/{id}")
def getProductById(id:int):
    allProducts = getAllProducts()
    for product in allProducts:
        if product["id"] == id:
            return product
    return HTTPException(status_code=404, detail=f"Product not found for {id}")

@productRoute.post("/create")
def createProduct(product:CreateProduct):
    products = getAllProducts()
    new_product=product.model_dump()
    next_id=max([p["id"] for p in products])+1
    new_product["id"]=next_id
    products.append(new_product)
    createProduct(products)
    return HTTPException(status_code=201, detail="Product created successfully")