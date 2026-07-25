from fastapi import FastAPI
from routers import user
from dependencies import lifespan
import uvicorn

app = FastAPI(
    title= "Fraud Detection System",
    version='1.0.0',
    lifespan=lifespan
)

@app.get("/", tags=['General'])
def home():
    return {'message': 'This is the home page'}

app.include_router(user.router)

if __name__ == '__main__':
    uvicorn.run("main:app", host='127.0.0.1', port=8005, reload=True)