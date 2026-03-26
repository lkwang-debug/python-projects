# -*- coding:utf-8 -*-
# @Author: Huangzk
# @Time: 2025/2/10 15:55
# @File: feishuRobot.py
import time
import json
import hmac
import hashlib
import base64
import requests

# 替换为你的 Webhook URL（无签名）或 Webhook URL + 签名
WEBHOOK_URL = "https://open.feishu.cn/open-apis/bot/v2/hook/14a6b555-adcd-4777-9107-463c80e5a0da"
SECRET = "GemAGQIWj23ndGRrnlZwFc"  # 机器人安全设置中的加签密钥


def generate_sign(timestamp,secret):

    # 拼接timestamp和secret
    string_to_sign = '{}\n{}'.format(timestamp, secret)
    hmac_code = hmac.new(string_to_sign.encode("utf-8"), digestmod=hashlib.sha256).digest()
    # 对结果进行base64处理
    sign = base64.b64encode(hmac_code).decode('utf-8')
    return sign


def send_feishu_message(content, at_all=False):
    """
    发送飞书消息
    :param content: 发送的文本内容
    :param at_all: 是否@所有人
    :return: 飞书API的响应
    """
    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "msg_type":"text",
        "content": {
            "text":content
        }
    }

    if SECRET:
        timestamp = str(int(time.time()))
        sign = generate_sign(timestamp,SECRET)
        data["timestamp"] = timestamp
        data["sign"] = sign

    if at_all:
        data["content"]["text"] += "\n@所有人"

    res = requests.post(WEBHOOK_URL,headers=headers,json=data)
    return res.text




if __name__ == '__main__':
    print(send_feishu_message("飞书机器人推送测试！🚀", at_all=True))
