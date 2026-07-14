from fastapi import APIRouter, Request
from pydantic import BaseModel
from Filter import verify_access

router = APIRouter(prefix="/api/pipeline", tags=["pipeline"])


class GetPipelinesRequest(BaseModel):
    ppId: int
@router.post("/get_pipelines")
@verify_access()
def get_pipelines(request: Request, userMsg: GetPipelinesRequest):
    return "";
    
 