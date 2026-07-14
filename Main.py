from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import logging
from datetime import datetime
from routers import pipeline, wx, sys, user, file, ques


'''
所有程序主入口
'''
app = FastAPI(title="pipeline")

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境中应更严格限制
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# 配置日志
current_date = datetime.now().strftime("%Y-%m-%d")  # 获取当前日期，格式化为“年-月-日”
log_filename = f"app_{current_date}.log"
logging.basicConfig(
    level=logging.ERROR, 
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[logging.FileHandler(log_filename, encoding='utf-8')])

# 注册全局异常处理器
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    # 记录异常
    current_time = datetime.now()
    # 格式化输出（年-月-日 时:分:秒）
    formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S")
    logging.error(f"{formatted_time}，请求 {request.url} 异常", exc_info=True)
    # 返回 JSON 响应
    result = JSONResponse(
        status_code=500,
        content={"code": 500, "msg": "服务器内部错误", "data": None}
    )
    return result

# 注册路由
app.include_router(pipeline.router)
app.include_router(wx.router)
app.include_router(sys.router)
app.include_router(user.router)
app.include_router(file.router)


if __name__ == "__main__":
    import uvicorn
    
    # 启动 uvicorn 服务器
    print("\n启动 FastAPI 服务器...")
    print("服务器地址: http://0.0.0.0:8000")
    print("API 文档: http://0.0.0.0:8000/docs")
    print("=" * 60 + "\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
    