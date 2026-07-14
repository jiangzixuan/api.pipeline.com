from functools import wraps
from fastapi import Request, HTTPException
from services import UserService as CheckinUserService
from inspect import iscoroutinefunction
from starlette.datastructures import UploadFile
import hashlib
import hmac
from typing import Dict, Any

secret_key = "7c5a3cda4254415e878baee8d052c3d9"

# 1. 定义鉴权装饰器（通用鉴权逻辑）
def verify_access(needToken: bool = True):
    """
    接口鉴权装饰器
    :param needToken: 可选，如果为 True，则验证 Token；否则仅验证签名
    """
    def decorator(func):
        @wraps(func)  # 保留原函数的元信息（如 __name__、文档字符串）
        async def wrapper(request: Request, *args, **kwargs):
            # 1. 提取请求中的 Token（从请求头 Authorization 中获取）
            if(needToken):
                auth_header = request.headers.get("Authorization")
                if not auth_header or not auth_header.startswith("Bearer "):
                    raise HTTPException(
                        status_code=401,
                        detail="未提供有效的 Token（格式：Bearer <token>）"
                    )
                token = auth_header.split(" ")[1].strip()  # 提取 Bearer 后的 Token
                # 验证 Token 有效性
                if not isTokenValid(request=request, token=token):
                    raise HTTPException(status_code=401, detail="无效的 Token")
            
            # 2. 验证是否有sign参数
            if request.method == "GET":
                params = dict(request.query_params)
            else:
                try:
                    # 提取 JSON 数据（小程序端 content-type: application/json）
                    params = await request.json()
                except Exception:
                    # 提取 form-data 数据（小程序端 content-type: multipart/form-data）
                    form_data = await request.form()
                    params = {}
                    for key, value in form_data.items():
                        # 排除 UploadFile 类型（文件）和 bytes 类型（二进制数据）
                        if not isinstance(value, (UploadFile, bytes)):
                            # 普通参数：转成字符串（确保与小程序端参数格式一致）
                            params[key] = str(value)
            
            # 将解析的参数保存到 request.state，供后续函数使用
            request.state.params = params
            client_sign = params.get("sign")
            if not (client_sign):
                raise HTTPException(
                    status_code=401,
                    detail="非法访问"
                )
            
            # 3. 验证签名
            if not verify_sign(params, secret_key, client_sign):
                raise HTTPException(
                    status_code=401,
                    detail="非法访问，签名验证失败"
                )
            
            # 4. 鉴权通过，执行原接口函数（可将用户信息传递给接口）
            if iscoroutinefunction(func):
                return await func(request, *args, **kwargs)
            else:
                return func(request, *args, **kwargs)
        
        return wrapper
    return decorator

def isTokenValid(request: Request, token: str):
    """
    根据请求路径的 prefix 判断使用哪个 UserService
    :param request: FastAPI Request 对象
    :param token: 要验证的 token
    :return: Token 是否有效
    """
    # 从请求路径中提取 prefix 来判断使用哪个 UserService
    path = request.url.path
    
    tk = CheckinUserService.GetToken(token)
    if len(tk) == 0:
        return False
    return True

def sort_params(params: Dict[str, Any]) -> str:
    """
    按参数名 ASCII 升序排序，拼接成 "key1=value1&key2=value2" 格式
    注意：值需转成字符串，None 值忽略，列表/字典需序列化（此处简化为 str()）
    """
    # 过滤 None 值，按 key 升序排序
    sorted_items = sorted(
        [(k, v) for k, v in params.items() if v is not None],
        key=lambda x: x[0]
    )
    # 拼接为 "key=value" 字符串（复杂类型可改用 json.dumps 序列化）
    return "&".join([f"{k}={str(v)}" for k, v in sorted_items])

def generate_sign(params: Dict[str, Any], secret_key: str) -> str:
    """
    生成签名：sorted_params + secret_key → SHA256 哈希
    :param params: 请求参数（不含 sign 本身）
    :param secret_key: 客户端与服务端约定的密钥（需保密）
    :return: 64 位 SHA256 签名（小写）
    """
    # 1. 排序参数并拼接
    sorted_str = sort_params(params)
    # 2. 拼接时间戳（若有）和密钥
    sign_str = f"{sorted_str}{secret_key}".encode("utf-8")
    # 3. HMAC-SHA256 计算签名（比纯 SHA256 更安全，密钥参与哈希）
    hmac_obj = hmac.new(secret_key.encode("utf-8"), sign_str, hashlib.sha256)
    return hmac_obj.hexdigest().lower()

def verify_sign(params: Dict[str, Any], secret_key: str, client_sign: str) -> bool:
    """
    验证签名：按相同规则重新计算签名，对比是否一致
    :param client_sign: 客户端传入的签名
    :return: 验证通过返回 True，否则 False
    """
    
    # 2. 重新计算签名（排除客户端传入的 sign 参数，避免循环依赖）
    server_params = {k: v for k, v in params.items() if k != "sign"}
    server_sign = generate_sign(server_params, secret_key)
    # 3. 对比签名（用 hmac.compare_digest 避免计时攻击）
    return hmac.compare_digest(server_sign, client_sign)