from fastapi import FastAPI,APIRouter,middleware
from router import router as user_router
import uvicorn

app = FastAPI()
app.include_router(router=user_router ,prefix="/user" )

if __name__ =="__main__":
    uvicorn.run("main:app",host="localhost", port=8000, reload=True)