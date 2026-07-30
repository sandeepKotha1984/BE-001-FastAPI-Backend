from fastapi import FastAPI
from app.routers.employee import router as employee_router


app = FastAPI()
app.include_router(employee_router)
@app.get("/")
def main():
    return {"Hello": "World"}
