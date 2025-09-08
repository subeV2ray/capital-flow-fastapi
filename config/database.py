# config/database.py
from config.mongo_config import get_async_mongo_client, settings
import motor.motor_asyncio

# 全局 MongoDB 客户端变量
mongo_client: motor.motor_asyncio.AsyncIOMotorClient = None


async def connect_to_mongo():
    """初始化 MongoDB 连接"""
    global mongo_client
    try:
        print(f"Connecting to MongoDB at {settings.MONGO_HOST}:{settings.MONGO_PORT}")
        print(f"Database: {settings.MONGO_DB}")
        if settings.MONGO_USERNAME:
            print(f"Username: {settings.MONGO_USERNAME}")

        mongo_client = get_async_mongo_client()
        # 测试连接和认证
        await mongo_client.admin.command('ping')
        print(f"MongoDB connected successfully to {settings.MONGO_DB}")
    except Exception as e:
        print(f"Failed to connect to MongoDB: {e}")
        print(f"Connection URI: {settings.MONGO_URI}")
        raise


async def close_mongo_connection():
    """关闭 MongoDB 连接"""
    global mongo_client
    if mongo_client:
        mongo_client.close()
        print("MongoDB connection closed")


async def get_database():
    """获取数据库实例的依赖项"""
    if mongo_client is None:
        raise RuntimeError("MongoDB client is not initialized")
    return mongo_client[settings.MONGO_DB]
