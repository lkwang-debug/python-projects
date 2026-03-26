# -*- coding:utf-8 -*-
# @Author: Huangzk
# @Time: 2024/6/6 9:37
# @File: time_test.py
"""
时间转成毫秒
"""
from datetime import datetime

def datetime_to_milliseconds(year, month, day, hour, minute, second):
    given_datetime = datetime(year, month, day, hour, minute, second)
    milliseconds = int(given_datetime.timestamp() * 1000)
    return milliseconds

if __name__ == '__main__':
    start_milliseconds = datetime_to_milliseconds(2024, 6, 5, 9, 0, 0)
    end_milliseconds = datetime_to_milliseconds(2024, 6, 6, 12, 0, 0)
    print(start_milliseconds)
    print(end_milliseconds)