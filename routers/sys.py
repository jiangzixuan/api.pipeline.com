from fastapi import APIRouter, Request, Depends
from pydantic import BaseModel
from controllers import SystemController
from Filter import verify_access

router = APIRouter(prefix="/api/sys", tags=["sys"])

class GetDictionariesRequest(BaseModel):
    categoryNum: int
    parentCode: int
    sign: str
@router.post("/getdictionaries")
@verify_access()
def get_dictionaries(request: Request, body: GetDictionariesRequest):
    return SystemController.GetDictionaries(body.categoryNum, body.parentCode)
