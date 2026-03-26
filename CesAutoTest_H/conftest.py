# -*- coding:utf-8 -*-
# @Author: Huangzk
# @Time: 2025/2/10 15:57
# @File: conftest.py
from common.feishuRobot import send_feishu_message
import time


def pytest_terminal_summary(terminalreporter,exitstatus,config):
    """
    pytest内置的钩子函数，函数名为固定写法，不可变更
    每次pytest测试完后，会自动化收集测试结果的数据
    :param terminalreporter: 内部终端报告对象，对象的ststs属性,pytest 提供的报告对象，可用于统计测试结果
    :param exitstatus: pytest 运行的退出状态码，0 代表全部通过，1 代表有失败
    :param config: pytest 配置对象，可获取运行时配置信息
    :return:
    """
    print(terminalreporter.stats)
    #收集测试用例总数
    case_total = terminalreporter._numcollected
    print(f'测试用例总数：{case_total}个')
    # 收集测试用例通过数
    passed = len(terminalreporter.stats.get('passed',[]))
    print(f'用例通过数：{passed}个')
    # 收集测试用例失败数
    failed = len(terminalreporter.stats.get('failed', []))
    print(f'用例失败数：{failed}个')
    # 收集测试用例错误数
    error = len(terminalreporter.stats.get('error', []))
    print(f'用例错误数：{error}个')
    # 收集测试用例跳过数
    skipped = len(terminalreporter.stats.get('skipped', []))
    print(f'用例跳过数：{skipped}个')
    # 收集测试用例时长
    duration = time.time() - terminalreporter._sessionstarttime
    print(f'测试用例执行时长：{duration}')

    #需要部署到jenkins持续集成当中去执行
    # oper = OperJenkins()
    # report = oper.get_build_report()

    content = f"""
        各位好，本次接口自动化测试报告执行结果如下,请注意失败及错误的接口：
        测试用例总数：{case_total}
        测试用例通过数：{passed}
        测试用例失败数：{failed}
        测试用例错误数：{error}
        测试用例跳过数：{skipped}
        测试用例执行时长：{duration}
        点击查看测试报告：null
    """
    send_feishu_message(content)