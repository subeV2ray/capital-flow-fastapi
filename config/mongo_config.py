# config/mongo_config.py
import motor.motor_asyncio
from typing import Optional
import os


class MongoSettings:
    # MongoDB 连接配置
    MONGO_HOST: str = os.getenv("MONGO_HOST", "127.0.0.1")
    MONGO_PORT: int = int(os.getenv("MONGO_PORT", 27017))
    MONGO_DB: str = os.getenv("MONGO_DB", "capital-flow")
    MONGO_USERNAME: Optional[str] = os.getenv("MONGO_USERNAME")
    MONGO_PASSWORD: Optional[str] = os.getenv("MONGO_PASSWORD")

    # 构建 MongoDB 连接字符串
    @property
    def MONGO_URI(self) -> str:
        if self.MONGO_USERNAME and self.MONGO_PASSWORD:
            # 添加 authSource=admin 参数
            return f"mongodb://{self.MONGO_USERNAME}:{self.MONGO_PASSWORD}@{self.MONGO_HOST}:{self.MONGO_PORT}/{self.MONGO_DB}?authSource=admin"
        else:
            return f"mongodb://{self.MONGO_HOST}:{self.MONGO_PORT}/{self.MONGO_DB}"


# 实例化配置对象
settings = MongoSettings()


# 创建异步 MongoDB 客户端
def get_async_mongo_client() -> motor.motor_asyncio.AsyncIOMotorClient:
    return motor.motor_asyncio.AsyncIOMotorClient(settings.MONGO_URI)


# 获取异步数据库实例
def get_async_database():
    client = get_async_mongo_client()
    return client[settings.MONGO_DB]
