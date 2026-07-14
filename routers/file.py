from fastapi import APIRouter, Request, UploadFile, File, Form
from controllers import FileController
from Filter import verify_access

router = APIRouter(prefix="/api/file", tags=["file"])

@router.post("/uploadpic")
@verify_access()
async def uploadpic(request: Request, openId: str = Form(...), sign: str = Form(...), file: UploadFile = File(...)):
    filepath = await FileController.upload_pic("pipeline", file)
    return filepath
