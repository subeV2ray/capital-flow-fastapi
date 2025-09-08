from fastapi import APIRouter, Depends

from config.database import get_database
from service.xml_info import query_xml_data

api_xml = APIRouter()


# 获取文件选项列表
@api_xml.get('/doc_list')
async def root():
    return {"message": "Hello World"}


# 获取文件tree
@api_xml.get('/doc_tree')
async def get_doc_info(doc_name: str):
    return await get_doc_info(doc_name)


# 获取tag信息
@api_xml.get('/tag_info')
async def get_tag_info(tag_name: str):
    return await get_tag_info(tag_name)


@api_xml.get('/mongo_test')
async def mongo_test(db=Depends(get_database)):
    return await query_xml_data(db)
