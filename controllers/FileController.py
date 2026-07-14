from fastapi import UploadFile, File, HTTPException
import os
from pathlib import Path
import uuid
import datetime

ALLOWED_EXTENSIONS = {'jpg', 'png', 'jpeg'}

def allowed_file(filename: str) -> bool:
        # 允许的文件扩展名
        return '.' in filename and \
            filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

async def upload_pic(type:str = "quespics", file: UploadFile = File(...)):
    # 检查文件类型
    if not allowed_file(file.filename):
        raise HTTPException(
            status_code=400, 
            detail="不支持的文件类型,仅允许 jpg, jpeg, png 格式的文件上传"
        )
    
    # 上传文件保存目录
    RETURN_PATH = f"/ques/{type}/"
    UPLOAD_DIR = f"/usr/mystaticfiles/ques/{type}"
    #UPLOAD_DIR = "F:/temp_files"

    current_date = datetime.datetime.now()
    yyyymm = current_date.strftime("%Y%m")
    UPLOAD_DIR = UPLOAD_DIR + "/" + yyyymm
    RETURN_PATH = RETURN_PATH + yyyymm + "/"

    Path(UPLOAD_DIR).mkdir(parents=True, exist_ok=True)

    try:
        # 生成唯一文件名
        file_ext = file.filename.split('.')[-1]
        unique_filename = f"{uuid.uuid4().hex}.{file_ext}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)
        
        # 保存文件
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        
        ret_file_path = f"/staticfile{RETURN_PATH}{unique_filename}"
        return ret_file_path
    
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"文件上传失败: {str(e)}"
        )
