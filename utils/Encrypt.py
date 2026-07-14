import hashlib
import random
import string

def md5(text: str, salt: str = None) -> tuple:
    """
    带盐值的 MD5 加密（适合密码存储）
    
    :param text: 待加密的字符串
    :param salt: 盐值（可选，若为 None 则自动生成随机盐值）
    :return: (加密后的 MD5 值, 使用的盐值)
    """
    # 生成随机盐值（8位字母+数字组合）
    if not salt:
        salt = ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    
    # 原始字符串 + 盐值 拼接后加密
    combined = text + salt
    md5_hash = hashlib.md5(combined.encode('utf-8'))  # 简写方式：直接传入 bytes
    
    return md5_hash.hexdigest()