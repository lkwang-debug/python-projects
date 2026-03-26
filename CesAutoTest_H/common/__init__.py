# -*- coding: utf-8 -*-
"""
@Time ： 2022/9/12 15:37
@Auth ： linxiaoyi
@File ：__init__.py.py
@IDE ：PyCharm

"""

import base64
import hashlib
import hmac
import json
import time

def base64url_encode(data):
    return base64.urlsafe_b64encode(data).rstrip(b'=')

def quick_generate_jwt(app_key, app_secret):
    header = {
        "alg": "HS256",
        "typ": "JWT"
    }
    payload = {
        "appKey": app_key,
        "timestamp": int(time.time())
    }

    # 构建头部和负载部分的 Base64URL 编码字符串
    encoded_header = base64url_encode(json.dumps(header).encode('utf-8'))
    encoded_payload = base64url_encode(json.dumps(payload).encode('utf-8'))

    # 构建签名部分
    signature = hmac.new(app_secret.encode('utf-8'), encoded_header + b'.' + encoded_payload, hashlib.sha256).digest()
    encoded_signature = base64url_encode(signature)

    # 构建完整的 JWT 令牌
    jwt_token = encoded_header + b'.' + encoded_payload + b'.' + encoded_signature

    return jwt_token.decode('utf-8')

if __name__ == '__main__':
    jwt_token = quick_generate_jwt("6905ba3aca6b4b209fbadcfeb1b3267f", "051d6717c0584793")
    print(jwt_token)
