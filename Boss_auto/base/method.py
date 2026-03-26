# -*- coding: utf-8 -*-
"""
@Time ： 2022/9/12 15:41
@Auth ： Huangzk
@File ：method.py
@IDE ：PyCharm

"""

import requests
import json
from ice import Ice
from pathlib import Path
import traceback,sys,importlib,os
import inspect
import logging
import slicepy2
import allure

class ApiRequest(object):
    def __init__(self):
        pass
    @allure.step("接口请求")
    def send_request(self,method,url,data=None,params=None,headers=None,cookies=None,json=None,files=None,auth=None,timeout=None,proxies=None,verify=None,cert=None,
                     PaIsMoCl=0, rootService=None, ip=None, port=0, model=None, othermodel=None, ModelClass_name=None,proxy_name=None, iceservice=None):
        if method.upper() == 'ICE':
            self.res=self.request_ice(PaIsMoCl=PaIsMoCl,rootService=rootService,ip=ip,port=port,model=model,othermodel=othermodel,ModelClass_name=ModelClass_name,proxy_name=proxy_name,iceservice=iceservice,params=params)
        else:
            if files:
                self.res= self.upload(method, url, files, data=data, params=params, headers=headers, cookies=cookies, json=json, auth=auth,timeout=timeout, proxies=proxies, verify=verify, cert=cert)
            else:
                self.res=requests.request(method=method,url=url,data=data,params=params,headers=headers,cookies=cookies,json=json,files=files,auth=auth,timeout=timeout,proxies=proxies,verify=verify,cert=cert)
                # self.res=requests.request(method=method, url=url, **kwargs)
        return self.res


    def upload(self,method,url,files,data=None,params=None,headers=None,cookies=None,json=None,auth=None,timeout=None,proxies=None,verify=None,cert=None):
        # print("upload.files:", type(files))
        # print("method:{}.url:{},files:{}".format(method,url,files))
        # print("headers:{}".format(headers))
        # fileparam = eval(repr(files))
        fileparam = eval(files)
        print("fileparam:",fileparam)
        for key in fileparam:
            # fileparam[key]=os.path.abspath(fileparam[key]) #20221108优化路径转义字符
            openfile = open(fileparam[key], 'rb')
            importfile = {key: openfile}
        res=requests.request(method=method,url=url,data=data,params=params,headers=headers,cookies=cookies,json=json,files=importfile,auth=auth,timeout=timeout,proxies=proxies,verify=verify,cert=cert)
        openfile.close()
        return res

    def request_ice(self,PaIsMoCl=0,rootService=None,ip=None,port=0,model=None,othermodel=None,ModelClass_name=None,proxy_name=None,iceservice=None,params=None):
        '''
        :param :PaIsMoCl:请求接口时，参数需要调用另一个模块的类的返回值作为入参则为1；直接用*args入参，则为0
        :param :rootService:接口模块的根文件名
        :param :ip:服务器地址
        :param port: 服务器端口
        :param model: 被测服务根模块名
        :param proxy_name: 代理的方法名
        :param othermodel: 参数需要调用另一个模块时，另一个模块名
        :param ModelClass_name: 参数需要调用另一个模块的类，该类名
        :param iceservice: 被测服务名（具体）
        :param params:被测服务参数
        :param varname:被测服务参数名
        :return: 打印接口返回值
        '''
        #拼接当前目录下slicepy2子目录路径，用于后续动态导入模块
        path = Path('./').cwd().joinpath('slicepy2')
        #Windows 路径处理，替换反斜杠为双反斜杠，防止路径错误
        path_new=str(path).replace('\\', '\\\\')
        sys.path.insert(0, path_new)
        #动态将路径插入到 Python 模块搜索路径，支持 importlib.import_module() 导入模块
        self.status=0
        ic=None
        try:
            ic=Ice.initialize(sys.argv) # # 初始化 Ice 通信环境
            Ip="%s:default -h %s -p %s"%(str(rootService),str(ip),str(port)) #拼接 ICE 的代理连接字符串，格式如：fileService:default -h 192.168.1.1 -p 10000
            base=ic.stringToProxy(Ip)  #使用 ICE 初始化好的通信器，将字符串转为代理对象
            import_model=importlib.import_module(model)  #动态导入传入的模块（即服务模块）
            cls=inspect.getmembers(import_model,inspect.isclass)  #使用 inspect 获取模块中所有类
            proxy=getattr(import_model,proxy_name)  #通过 getattr 获取模块下的代理类
            Service=proxy.checkedCast(base)  #将 base 代理对象强制转换为具体的服务类实例

            if not Service:
                raise RuntimeError("Invalid Proxy")
            else:
                if PaIsMoCl == 1:  # 请求接口时，参数需要调用另一个模块的类
                    import_othermodel=importlib.import_module(othermodel)  #动态导入参数模型模块
                    if isinstance(params, dict):  #如果传入参数是字典，解包传递给类构造方法（关键字参数）
                        ModelClass_params = getattr(import_othermodel, ModelClass_name)(**params)
                    else:
                        ModelClass_params=getattr(import_othermodel,ModelClass_name)(*params)  #如果传入参数是列表/元组，则作为位置参数传入
                    print("ModelClass_params:",ModelClass_params)
                    res = getattr(Service, iceservice)(ModelClass_params)  #调用服务方法，传入实体类对象作为参数
                    print("=================================================")
                elif PaIsMoCl == 0: # 请求接口时，参数不需要调用另一个模块的类，直接使用输入的参数
                    if isinstance(params, dict):  #调用时判断参数类型，如果是字典则解包传入，否则直接作为位置参数传入
                        res=getattr(Service,iceservice)(**params)
                    else:
                        res = getattr(Service, iceservice)(*params)

                elif PaIsMoCl == 2:#请求commonService调用接口
                    params = list(params)  #将参数转为列表，便于位置索引
                    if len(params) == 3:  #第三个参数字符串转为 bytearray 形式
                        byarray = bytearray(params[2], encoding='utf-8')
                        import_othermodel = importlib.import_module(othermodel)
                        ModelClass_params = getattr(import_othermodel, ModelClass_name)(params[0], params[1], byarray)  # 调用的类
                        tresutlt = Service.invoke(ModelClass_params)  #使用 invoke 方法调用服务（返回值为元组）
                        res = tresutlt[1].result.decode('utf-8')  #解析结果并 decode 为字符串
                    else:
                        res=None
                        res = "params is invalid"  #参数不满足 3 个时，标记为非法
                else:
                    res=None
                    res = "PaIsMoCl is invalid value"   #如果 PaIsMoCl 不是 0、1、2，则认为配置错误
                return res

        except:
            e=traceback.print_exc()  #捕获异常并打印栈信息，同时记录日志并将状态标记为失败
            self.status = 1
            logging.info("出现异常，异常消息：" + str(e))
            # return 'Fail'
        finally:
            if ic:
                # Clean up
                try:
                    ic.destroy()    #无论是否异常，都执行 ic.destroy() 关闭连接；异常时打印栈信息
                    print("--------------------------------------------------------------------------------")
                except:
                    traceback.print_exc()
                    self.status = 1

        sys.exit(self.status)    #使用 sys.exit() 退出程序并返回状态码





if __name__ == '__main__':
    from urllib.parse import urlencode
    import json
    from pathlib import Path
    # url = 'https://oauth.haoshitong.com/oauth2/token'
    # headers = {"content-type": "application/x-www-form-urlencoded",
    #            "Authorization": "Basic aDUtY2xpZW50OjczNzlkYjFhLWUxNzMtNGM4ZS04OTVkLTNiNGMzOTMzOWU1OA=="}
    # data = {"grant_type": "password", "username": "testpy@hst.com", "password": "123456"}
    # to_data=eval(str(data))
    ApiRequest=ApiRequest()
    # res=ApiRequest.send_request(method='post',url=url,headers=headers,data=to_data)
    # access_token=res.json()['access_token']
    # # print("res：",res)
    # # print("text：",res.text)
    # # print("json：",res.json)
    # upload_url="https://bss-api.haoshitong.com/api/meetings/948947/authorizations/excel"
    # upload_header={"Authorization":"bearer "+access_token}
    # file=json.dumps({"file":"F:\\Test\\Interface\\Python自动化\\project_new\\data\\会议授权模板管理员.xlsx"})
    # uplod_res = ApiRequest.upload(method='post', url=upload_url, headers=upload_header, files=file)
    # uplod_res2=ApiRequest.send_request(method='post',url=upload_url,files=file,headers=upload_header)
    #
    # print("res：",uplod_res)
    # print("text：",uplod_res.text)
    # print("json：",uplod_res.json)

    # sys.path.append("F:\\Test\\Interface\\Python自动化\\git_api\\test\\slicepy2")
    # rootService = 'companyService'
    # ip = '47.113.118.87'
    # port = 33001
    # model = 'com.fastonz.fmserver.companyMgr'
    # proxy_name = 'CompanyServicePrx'
    # iceservice = 'GetCompanyLicenseCount'
    # params = {'companyID':46425, 'servicesID':1}
    # ApiRequest.request_ice(rootService,ip,port,model,proxy_name,iceservice,params)
    PaIsMoCl = 1,
    rootService = 'roomService'
    ip = '47.113.118.87'
    port = 33001
    model = 'com.fastonz.fmserver.roomMgr'
    othermodel = 'com.fastonz.fmserver.model'
    ModelClass_name = 'RoomRouteModel'
    proxy_name = 'RoomServicePrx'
    iceservice = 'UpdateRoomRouteInfo'
    params = ("aaaa", 111, "bbbb", "cccc", "ddddfff", 222, "ffff", "gggg", "hhhh", 333)
    # params={'roomID': 33164, 'serviceID': 1075, 'userName': 'scott', 'userIP': '192.168.1.23', 'isLogin': 1, 'eventCode': 1,
    #  'eventDesc': 'fdsfsa', 'companyID': 595}
    ApiRequest.send_request(method='ice',url='',PaIsMoCl=1,rootService=rootService,ip=ip,port=port,model=model,othermodel=othermodel,ModelClass_name=ModelClass_name,proxy_name=proxy_name,iceservice=iceservice,params=params)


