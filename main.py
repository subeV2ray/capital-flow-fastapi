# main.py
from fastapi import FastAPI
import uvicorn
from api.xmlAPI import api_xml
from config.database import connect_to_mongo, close_mongo_connection
import traceback

app = FastAPI()
app.include_router(api_xml, tags=["xml"])


# 应用启动事件
@app.on_event("startup")
async def startup_db_client():
    try:
        await connect_to_mongo()
        print("Application startup completed successfully")
    except Exception as e:
        print(f"Failed to start application: {e}")
        print(f"Traceback: {traceback.format_exc()}")
        raise


# 应用关闭事件
@app.on_event("shutdown")
async def shutdown_db_client():
    try:
        await close_mongo_connection()
        print("Application shutdown completed successfully")
    except Exception as e:
        print(f"Error during shutdown: {e}")


if __name__ == '__main__':
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
