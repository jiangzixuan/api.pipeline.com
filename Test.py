
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import logging
from datetime import datetime
from routers import pipeline as checkin_llm, wx as checkin_wx, sys as checkin_sys, user as checkin_user, checkin as checkin_checkin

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

def test_xxx():
    """
    测试 xxx 功能
    """
    

if __name__ == "__main__":
    
    
    test_xxx()