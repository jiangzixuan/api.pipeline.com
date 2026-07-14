from services import SystemService
from models.ResponseModel import ResponseModel
from datetime import datetime
from decimal import Decimal

def GetDictionaries(categoryNum:int, parentCode:int):
    res = SystemService.GetDictionaries(categoryNum, parentCode)
    result = ResponseModel()
    result.code = 200
    result.msg = "success"
    result.data = res
    return result