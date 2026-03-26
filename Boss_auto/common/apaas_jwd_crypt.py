# -*- coding:utf-8 -*-
# @Author: Huangzk
# @Time: 2023/11/8 16:46
# @File: apaas_jwd_crypt.py
import base64
import hashlib
import hmac
import json
import time
import requests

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
    app_key = "6905ba3aca6b4b209fbadcfeb1b3267f"
    app_secret = "051d6717c0584793"
    jwt_token = quick_generate_jwt(app_key, app_secret)
    print(jwt_token)
    headers = { "Content-Type": "application/json","Authorization":"Bearer "+ jwt_token}

    url = "http://192.168.6.160:21080//paas/depart/v1/create"
    data = {"departName": "auto_test3","parentDepartId": 1}

    resp = requests.post(url=url, headers=headers, json=data)
    print(resp.json())
