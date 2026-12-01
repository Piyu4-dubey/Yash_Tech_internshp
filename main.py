from fastapi import FastAPI  #FastAPI is class
from app.routers.proucts import router as product_router
app = FastAPI(title="Fastapi training class",
              description="my first fastapp ",
              version="1.0.0"
)
product = {
    1:{"name":"Laptop","price":2300},2:{"name":"mobile","price":3400}
}
@app.get("/")
def wish():
    return "welcome to web app" 

@app.get("/products/{product_id}")
def get_product(product_id:int):
    return product[product_id]




@app.get("/health")
async def health_check()->dict[str,str]:
    return {"status":"ok"}

@app.get("/{product_id}")
async def get_product(product_id:int)->dict[str,int|str]:
    return {"product_id":product_id,"name":"LAptop"}

#adding product_router
app.include_router(product_router,prefix="/products",tags=["Products API"])

#default main app rouet
def main_api():
    return{
        "message":"shop cart"
    }
    
