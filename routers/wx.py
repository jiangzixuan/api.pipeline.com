from fastapi import APIRouter, Request, Depends
from pydantic import BaseModel
from controllers import WXController
from Filter import verify_access

router = APIRouter(prefix="/api/wx", tags=["wx"])

class Code2SessionRequest(BaseModel):
    code: str
    sign: str
@router.post("/code2session")
@verify_access(needToken=False)
def get_code2session(request: Request, body: Code2SessionRequest):
    return WXController.getWXCode2Session(body.code)