import base64
import time
import hashlib


def sha256(secret):
    """计算 SHA-256 哈希值"""
    s = hashlib.sha256()
    s.update(secret.encode('utf-8'))
    return s.hexdigest()


def create_auth():
    """生成认证信息"""

    # 获取当前时间戳，并转为字符串
    timestamp = str(round(time.time() * 1000))

    # 设置密钥
    secret = 'HpQi5csSMrufkM)b&#YWVlr7o*wWUG3G'

    # 编码头部和载荷数据
    header = base64.b64encode(b'{"alg": "SHA256"}').decode()
    payload = base64.b64encode('{{"key": "{0}", "timestamp": {1}}}'.format("4QY08Kyh",timestamp).encode()).decode()

    # 计算签名并编码
    signature = sha256(header + payload + secret)
    # signature_encoded = base64.b64encode(signature.encode()).decode()

    # 组合成认证信息
    auth_info = '{0}.{1}.{2}'.format(header, payload, signature)

    return auth_info
 

if __name__ == '__main__':
    auth_data = create_auth()
    print(auth_data)


