# -*- coding:utf-8 -*-
# @Author: Huangzk
# @Time: 2023/11/8 17:04
# @File: apaas_platform_ws_client.py

import time
import requests
import json
import websocket
import threading
import hashlib
from Crypto.Cipher import AES
from binascii import b2a_hex, a2b_hex


class WsClient(object):
    def __init__(self, get_ws_addr_api="http://139.9.73.119:9093/platform/service/address",
                 venderId="9cbc4ae8e65a4f12b12b85f4363ec011",
                 sign="00df6fa4480103a3cce7019b4e7b4962326349b0e7297fecf50ccb964124f5b7",
                 cloudId="58e14f15fc114522b4295553f895d411",
                 venderSecet="d4062bfd-e7cf-4f35-b48a-64b32def2911"):
        self.full_message_list = []
        self.message_list = []
        self.get_ws_addr_api = get_ws_addr_api
        self.venderId = venderId
        self.sign = sign
        self.cloudId = cloudId
        self.venderSecet = venderSecet
        self.timestamp = int(time.time() * 1000)
        self.credential = hashlib.sha256()
        self.credential.update(self.venderId + self.venderSecet + str(self.timestamp))
        self.credential = self.credential.hexdigest()

        global CMD_ID_LOGIN, CMD_ID_GET_CLOUD_LIST, CMD_ID_TERMINAL_REGISTER, \
            CMD_ID_TERMINAL_CANCELLATION, CMD_ID_TERMINAL_STATUS_REPORT, \
            CMD_ID_TERMINAL_QUERY_INFO, CMD_ID_CALL_TERMINAL_JION_MEETING, CMD_ID_GET_PLAYURL_BY_FILEID
        CMD_ID_LOGIN = 1001
        CMD_ID_GET_CLOUD_LIST = 1003
        CMD_ID_TERMINAL_REGISTER = 1101
        CMD_ID_TERMINAL_CANCELLATION = 1103
        CMD_ID_TERMINAL_STATUS_REPORT = 1105
        CMD_ID_TERMINAL_QUERY_INFO = 1107
        CMD_ID_CALL_TERMINAL_JION_MEETING = 1601
        CMD_ID_GET_PLAYURL_BY_FILEID = 1705


    def start(self):
        websocket.enableTrace(True)
        wss_url = self.get_ws_addr()
        if type(wss_url) is json:
            if wss_url.json()["code"] != 0 or wss_url.json()["msg"] != "OK":
                return False
        conection_ws = websocket.WebSocketApp(
            wss_url,
            on_message=self.on_message,
            on_error=self.on_error,
            on_close=self.on_close,
            on_open=self.on_open
        )
        key_dict = {
            "ping_interval": 60,
            "ping_timeout": 30
        }
        ws_th = threading.Thread(target=conection_ws.run_forever, kwargs=key_dict)
        ws_th.start()
        time.sleep(1)
        return conection_ws

    def ws_stop(self, conection_ws):
        try:
            conection_ws.close()
            return 0
        except Exception as e:
            return e

    def login(self, conection_ws):
        self.message_list = []  # 清空消息收集器
        login_msg = \
            {
                "msgId": CMD_ID_LOGIN,
                "msgSeq": 1,
                "data": {
                    "venderId": self.venderId,
                    "cloudId": self.cloudId,
                    "timestamp": self.timestamp,
                    "credential": self.credential
                }

            }
        login_msg = json.dumps(login_msg)
        self.on_open(conection_ws, login_msg)
        time.sleep(1)
        for i in self.message_list:
            if '"msgId":1002' in i:
                return i
        return False

    def get_cloud_list(self, conection_ws, page=1, size=10):
        self.message_list = []  # 清空消息收集器
        get_cloud_list_msg = \
            {
                "msgId": CMD_ID_GET_CLOUD_LIST,
                "msgSeq": 1,
                "data": {
                    "page": page,
                    "size": size
                }
            }
        get_cloud_list_msg = json.dumps(get_cloud_list_msg)
        self.on_open(conection_ws, get_cloud_list_msg)
        time.sleep(1)
        for i in self.message_list:
            if '"msgId":1004' in i:
                return i
        return False

    def terminal_register(self, conection_ws, data):
        self.message_list = []  # 清空消息收集器
        terminal_register_msg = \
            {
                "msgId": CMD_ID_TERMINAL_REGISTER,
                "msgSeq": 1,
                "data": data
            }
        terminal_register_msg = json.dumps(terminal_register_msg)
        self.on_open(conection_ws, terminal_register_msg)
        time.sleep(1)
        for i in self.message_list:
            if '"msgId":1102' in i:
                return i
        return False

    def terminal_cancellation(self, conection_ws, venderId, cloudId, roomVids):
        self.message_list = []  # 清空消息收集器
        terminal_cancellation_msg = \
            {
                "msgId": CMD_ID_TERMINAL_CANCELLATION,
                "msgSeq": 1,
                "data": {
                    "venderId": venderId,
                    "cloudId": cloudId,
                    "roomVids": roomVids
                }
            }
        terminal_cancellation_msg = json.dumps(terminal_cancellation_msg)
        self.on_open(conection_ws, terminal_cancellation_msg)
        time.sleep(1)
        for i in self.message_list:
            if '"msgId":1104' in i:
                return i
        return False

    def terminal_status_report(self, conection_ws, data):
        self.message_list = []  # 清空消息收集器
        terminal_status_report_msg = \
            {
                "msgId": CMD_ID_TERMINAL_STATUS_REPORT,
                "msgSeq": 1,
                "data": data
            }
        terminal_status_report_msg = json.dumps(terminal_status_report_msg)
        self.on_open(conection_ws, terminal_status_report_msg)
        time.sleep(1)
        for i in self.message_list:
            if '"msgId":1106' in i:
                return i
        return False

    def terminal_query_info(self, conection_ws, roomVid):
        self.message_list = []  # 清空消息收集器
        terminal_query_info_msg = \
            {
                "msgId": CMD_ID_TERMINAL_QUERY_INFO,
                "msgSeq": 1,
                "data": {
                    "roomVid": roomVid
                }
            }
        terminal_query_info_msg = json.dumps(terminal_query_info_msg)
        self.on_open(conection_ws, terminal_query_info_msg)
        time.sleep(1)
        for i in self.message_list:
            if '"msgId":1108' in i:
                return i
        return False

    def call_terminal_jion_meeting(self, conection_ws, roomId, inviteCode, roomAddr, inviteName, caller_roomVid,
                                   caller_name, callee, callType, content):
        """
        :param conection_ws: 对象类型，待发送的ws客户端对象
        :param roomId: int类型，待加入房间
        :param inviteCode: str类型， 房间邀请码
        :param roomAddr: str类型， 登录的前置服务地址
        :param inviteName: str类型， 课程名称
        :param caller_roomVid: str类型，主叫信息-设备标识
        :param caller_name: str类型，主叫信息-设备名称
        :param callee: list类型， 被叫信息
        :param callType: int类型，呼叫类型，1-强制加入房间，终端收到呼叫请求，必须无条件接受。2-询问加入房间，终端收到呼叫请求，可以接受也可以拒绝。
        :param content: json类型，自定义内容
        :return:
        """
        self.message_list = []  # 清空消息收集器
        call_terminal_jion_meeting_msg = \
            {
                "msgId": CMD_ID_CALL_TERMINAL_JION_MEETING,
                "msgSeq": 1,
                "data": {
                    "roomId": roomId,
                    "inviteCode": inviteCode,
                    "roomAddr": roomAddr,
                    "inviteName": inviteName,
                    "caller": {
                        "roomVid": caller_roomVid,
                        "name": caller_name
                    },
                    "callee": callee,
                    "callType": callType,
                    "content": content
                }
            }
        call_terminal_jion_meeting_msg = json.dumps(call_terminal_jion_meeting_msg)
        self.on_open(conection_ws, call_terminal_jion_meeting_msg)
        time.sleep(1)
        for i in self.message_list:
            if '"msgId":1602' in i:
                return i
        return False

    # 获取媒体文件点播地址
    def get_playUrl_by_fileId(self, conection_ws, fileId):
        self.message_list = []  # 清空消息收集器
        get_playUrl_by_fileId_msg = \
            {
                "msgId": CMD_ID_GET_PLAYURL_BY_FILEID,
                "msgSeq": 1,
                "data": {
                    "fileId": fileId
                }
            }
        get_playUrl_by_fileId_msg = json.dumps(get_playUrl_by_fileId_msg)
        self.on_open(conection_ws, get_playUrl_by_fileId_msg)
        time.sleep(1)
        for i in self.message_list:
            if '"msgId":1706' in i:
                return i
        return False

    def on_message(self, conection_ws, message):
        self.message_list.append(str(message))
        self.full_message_list.append(str(message))
        print(message)
        pass

    def on_error(self, conection_ws, error):
        print(error)

    def on_close(self, conection_ws):
        msg = \
            {
                "business": "EGW",
                "id": 20002
            }
        conection_ws.send(json.dumps(msg))
        print("### closed ###")

    def on_open(self, conection_ws, msg):
        print("Will send msg is : " + str(msg))
        conection_ws.send(msg)

    def get_ws_addr(self):
        url = self.get_ws_addr_api
        payload = {
            "venderId": self.venderId,
            "sign": self.credential,
            "cloudId": self.cloudId,
            "timestamp": self.timestamp,
            "serviceType": 1
        }
        headers = {
            'Content-Type': "application/json",
            'Cache-Control': "no-cache",
        }
        res = requests.post(url=url, data=json.dumps(payload), headers=headers)
        print(res.text)
        self.full_message_list.append(res.text)
        try:
            result = res.json()["result"][0]
            print(result)
            return result
        except Exception:
            return res

    def get_full_message(self):
        full_message = ""
        for n in self.full_message_list:
            full_message += str(n) + "\n"
        return full_message

    def get_last_message(self):
        last_message = ""
        for n in self.full_message_list[0:5]:
            last_message += str(n) + "\n"
        return last_message



    def password_AES(self, password):
        self.credential = hashlib.sha256()
        self.credential.update(self.venderId + self.venderSecet + str(self.timestamp))
        self.credential = self.credential.hexdigest()


class PlatformTerminal(object):
    def __init__(self, roomVid, password, manufacturer, deviceName, deviceType, systemVer,
                 softwareVer, sn, nodeId, state, desc):
        self.roomVid = roomVid
        self.password = password
        self.manufacturer = manufacturer
        self.deviceName = deviceName
        self.deviceType = deviceType
        self.systemVer = systemVer
        self.softwareVer = softwareVer
        self.sn = sn
        self.nodeId = nodeId
        self.state = state
        self.desc = desc

    def terminal_data(self):
        terminal_data = {
            "roomVid": self.roomVid,  # 终端标识
            "password": self.password,  # 互动访问秘钥
            "manufacturer": self.manufacturer,  # 终端厂商名称
            "deviceName": self.deviceName,  # 终端名称，
            "deviceType": self.deviceType,  # 终端类型
            "systemVer": self.systemVer,  # 系统版本
            "softwareVer": self.softwareVer,  # 软件版本
            "sn": self.sn,  # 终端序列号
            "nodeId": self.nodeId,  # 终端所在的部门树
            "state": self.state,  # 终端状态
            "desc": self.desc  # 备注或描述
        }
        return terminal_data


class PasswordAES(object):
    def __init__(self, venderId, cloudId, venderSecet):  # key为aes秘钥,mode为加密模式
        self.key = ""
        self.mode = AES.MODE_CBC
        self.iv = ""
        self.length = AES.block_size
        self.venderId = venderId
        self.cloudId = cloudId
        self.venderSecet = venderSecet
        self.msg = ""

    def get_password(self, msg):
        credential = hashlib.sha256()
        credential.update(self.venderId + self.cloudId + self.venderSecet)
        credential = credential.hexdigest()

        self.key = credential[:32]  # 秘钥CBC模式的长度必须为32
        self.iv = credential[32:48]
        self.msg = msg  # 加密字符串
        self.msg = self.pad(self.msg)
        cipher = self.encrypt(self.msg, len(self.msg))  # 返回值是内存中的16进制字符串
        print(cipher)
        plainText = self.decrypt(cipher)  # 解密函数,秘钥在aes初始化的时候设置好了,aes是对称加密的,加密的秘钥和解密的秘钥是一样的
        print(plainText)
        return cipher

    def pad(self, text):
        count = len(text.encode('utf-8'))
        add = self.length - (count % self.length)
        entext = text + (chr(add) * add)
        return entext

    def encrypt(self, text, count):  # text的为要加密的文本或者二进制流,count为加密数据的长度
        cryptor = AES.new(self.key, self.mode, self.iv)
        length = 16
        if count < length:
            add = (length - count)
            # \0 backspace
            text = text + ('\0' * add)
        elif count > length:
            add = (length - (count % length))
            text = text + ('\0' * add)
        self.cipherText = cryptor.encrypt(text)
        return b2a_hex(self.cipherText)  # 将内存中的数据已16进制字符串打印出来

    def decrypt(self, cipherText):  # cipherText类型为16进制字符串如:"fa0345da",一般为32个字节长度
        cryptor = AES.new(self.key, self.mode, self.iv)
        plainText = cryptor.decrypt(a2b_hex(cipherText))  # 将秘钥转换为二进制流
        return plainText  # 返回值为二进制流，因为有很多不可打印字符


if __name__ == '__main__':
    # c = WsClient()
    # ws_c = c.start()
    # a = c.login(ws_c)
    # a1 = c.get_cloud_list(ws_c)


    cryptor = PasswordAES(venderId="3a77814c1adb432caea1592f58caa8b1", cloudId="0e48a35062ca4f3ca4e9026881368850",
                          venderSecet="1da64aa0-2fba-4e50-82a1-2353c9e8b5aa")  # 这里选用的是ECB模式
    msg = 'Hst12345678'  # 加密字符串
    msg = cryptor.get_password(msg)
    print(msg)

    time.sleep(9999)