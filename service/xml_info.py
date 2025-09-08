# service/xml_info.py
from fastapi import Depends

from config.database import get_database  # 从新的位置导入


async def get_db_data(key: str, value: str, db=Depends(get_database)):
    """
    根据传入的参数查询数据库
    """
    result = await db.collection.find_one({key: value})
    return result


async def get_xml_info(xml_id: str, db=Depends(get_database)):
    """
    根据 XML ID 查询信息
    """
    result = await db.xml_collection.find_one({"xml_id": xml_id})
    return result


async def query_xml_data(
        db=Depends(get_database)
):
    """
    根据多种条件查询 XML 数据
    """

    cursor = db.xml_collection.find()
    results = await cursor.to_list(length=100)
    return results
