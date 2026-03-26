# -*- coding:utf-8 -*-
# @Author: Huangzk
# @Time: 2023/11/15 14:29
# @File: 生成随机数.py

"""
生成纯数字随机数
"""

import random
import string
import time
from six import unichr


def generate_random_string():
    characters = string.digits  # 包含大小写字母、数字和下划线的字符集合
    length = random.randint(1, 32)  # 随机生成长度在1到32之间的数字
    return ''.join(random.choice(characters) for _ in range(length))  # 从字符集合中选择指定长度的字符并拼接成字符串



# 示例用法
random_string = generate_random_string()
print(random_string)


"""
#生成中文字符的随机数
"""
import random

def generate_random_chinese_string():
    start = 0x4E00  # 汉字起始的Unicode码点
    end = 0x9FA5 # 汉字结束的Unicode码点
    length = 32  # 指定生成的字符串长度为32
    return u''.join(unichr(random.randint(start, end)) for _ in range(length))  # 生成随机汉字并拼接成字符串
"""
在Python 2中，u''.join(chars)是用于将一个字符列表（或可迭代对象）连接成一个Unicode字符串的方法。它通过空字符串前缀u''来表示连接后的结果为Unicode字符串
chars = ['H', 'e', 'l', 'l', 'o']
result = u''.join(chars)
print(result)  ---> Hello
"""

random_chinese_string = generate_random_chinese_string()
print(random_chinese_string)




"""
#生成纯英文的随机数
string.ascii_letters 是一个包含所有ASCII字母（大写和小写）的字符串。例如，'a'、'b'、'c'、'A'、'B'、'C'等。
string.ascii_lowercase 是一个字符串常量，它包含了所有的小写字母。具体来说，它包括了从小写字母 'a' 到 'z' 的所有字符。
string.ascii_uppercase 是一个字符串常量，它包含了所有的大写字母。具体来说，它包括了从大写字母 'A' 到 'Z' 的所有字符。
random.choice()函数从给定的序列中随机选择一个元素。
for _ in range(length) 循环迭代length次
"""
import random
import string

def generate_random_english_string():
    length = 32  # 指定生成的字符串长度为32
    return ''.join(random.choice(string.ascii_letters) for _ in range(length))  # 生成随机英文字符并拼接成字符串

random_english_string = generate_random_english_string()
print(random_english_string)


#生成32个字符的中文+全角字符+数字+特殊字符的组织名称

def generate_random_chinese_fullwidth_num_special_string():
    start = 0x4E00  # 汉字起始的Unicode码点
    end = 0x9FA5   # 汉字结束的Unicode码点
    length = 32    # 指定生成的字符串长度为32

    # 全角字符范围：\uFF00 到 \uFFEF
    fullwidth_start = 0xFF00 #0xFF00是Unicode编码中的特殊字符，表示全角形式的拉丁字母和半角形式的片假名（日文假名）之间的转换
    fullwidth_end = 0xFFEF  #0xFFEF是Unicode编码中的特殊字符"全角间距空格"（Fullwidth No-Break Space）的编码

    # 数字和特殊字符
    digits_and_special_chars = string.digits + string.punctuation.replace("'", "").replace('"', "")
    """
    "string.digits"是Python中的一个常量字符串，包含了0到9的所有数字字符
    string.punctuation是Python中的一个字符串常量，包含了所有的标点符号字符。
    通过调用.replace("'", "").replace('"', "")方法，可以将该字符串中的单引号和双引号删除，得到一个不包含单引号和双引号的标点符号字符串
    """

    # 生成随机字符串
    chars = []
    for _ in range(length):
        char_type = random.choice(["chinese", "fullwidth", "digit_special"])
        if char_type == "chinese":
            char = unichr(random.randint(start, end))
        elif char_type == "fullwidth":
            char = unichr(random.randint(fullwidth_start, fullwidth_end))
        else:
            char = random.choice(digits_and_special_chars)
        chars.append(char)

    return u''.join(chars)
random_string = generate_random_chinese_fullwidth_num_special_string()
print(random_string.encode('utf-8'))
"""
在Python 2中，u''.join(chars)是用于将一个字符列表（或可迭代对象）连接成一个Unicode字符串的方法。它通过空字符串前缀u''来表示连接后的结果为Unicode字符串
chars = ['H', 'e', 'l', 'l', 'o']
result = u''.join(chars)
print(result)  ---> Hello
"""



"""
生成包含大小写、数字和下划线的字符集合
"""
import random
import string
import time

def generate_random_string():
    characters = string.ascii_letters + string.digits + '_'  # 包含大小写字母、数字和下划线的字符集合
    length = random.randint(1, 32)  # 随机生成长度在1到32之间的数字
    return ''.join(random.choice(characters) for _ in range(length))  # 从字符集合中选择指定长度的字符并拼接成字符串

# 示例用法
random_string = generate_random_string()
print(random_string)


"""
生成32位字符的中文
"""
import random

def generate_random_chinese_string():
    start = 0x4E00  # 汉字起始的Unicode码点
    end = 0x9FA5 # 汉字结束的Unicode码点
    length = 33  # 指定生成的字符串长度为32
    return u''.join(unichr(random.randint(start, end)) for _ in range(length))  # 生成随机汉字并拼接成字符串

random_chinese_string = generate_random_chinese_string()
print(random_chinese_string)


"""
生成32位英文字符串
"""
import random
import string

def generate_random_english_string():
    length = 32  # 指定生成的字符串长度为32
    return ''.join(random.choice(string.ascii_letters) for _ in range(length))  # 生成随机英文字符并拼接成字符串

random_english_string = generate_random_english_string()
print(random_english_string)



"""
生成64位中文加数字的随机字符串
"""
def generate_random_string(length=65):
    chinese_chars = [chr(random.randint(0x4e00,0x9fff)) for _i in range(length)] #列表推导式，用于生成包含指定数量中文字符的列表 ,chr()函数则将 Unicode 编码转换为对应的字符
    digits = ''.join(random.choice('0123456789') for _i in range(length)) #函数用于从数字序列中随机选择一个数字。通过对这个过程重复执行，我们就可以生成指定数量（length）的随机数字

    combined_str = chinese_chars + digits
    shuffled_str = ''.join(random.sample(combined_str),len(combined_str))
    return combined_str

