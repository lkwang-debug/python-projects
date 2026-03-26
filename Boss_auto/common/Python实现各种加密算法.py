# -*- coding:utf-8 -*-
# @Author: Huangzk
# @Time: 2023/11/8 10:56
# @File: Base64加密.py

"""
我们所说的加密方式，都是对二进制编码的格式进行加密的，
对应到Python中，则是我们的Bytes。所以当我们在Python中进行加密操作的时候，要确保我们操作的是Bytes，否则就会报错。将字符串和Bytes互相转换可以使用encode()和decode()方法
"""

"""
(1)  使用encode()编码
encode()：str对象的方法，用于将字符串转换为二进制数据（即bytes），也称为“编码”
"""

#使用encode（）编码
str = "test测试黄志康"
byte = str.encode("GBK") #采用GBK编码转化为二进制，不处理异常
print("原字符:",str)
print("字符串转换成二进制：",byte) # b'test\xb2\xe2\xca\xd4\xbb\xc6\xd6\xbe\xbf\xb5'

#使用decode（）解码
byte = b'test\xb2\xe2\xca\xd4\xbb\xc6\xd6\xbe\xbf\xb5'
str_new = byte.decode("GBK")
print("二进制转成字符串：",str_new)
"""
在设置解码采用的字符编码时，需要与编码时采用的字符编码一致。使用decode()方法时，同样不会修改原字符串。
"""



"""
 1、简介

Base64是密码学的基石，用64个字符来表示任意二进制数据的方法。可以将任意的二进制数据进行Base64编码。所有的数据都能被编码为并只用65个字符就能表示的文本文件（ 65字符：A~Z a~z 0~9 + / = ）。

2、编码原理
1.将所有字符转化为ASCII码。
2.将ASCII码转化为8位二进制 。
3.将二进制3个归成一组(不足3个在后边补0)共24位，再拆分成4组，每组6位。
4.统一在6位二进制前补两个0凑足8位。
5.将补0后的二进制转为十进制。
6.从Base64编码表获取十进制对应的Base64编码

"""
# import base64
#
# def Ebase64(self,args):
#     utf8_str = str(args).encode("utf-8")
#     base64_str = base64.b64encode(utf8_str).decode("utf-8")
#     return base64_str






"""
三、MD5加密
1、简介
MD5加密即message-digest algorithm 5（信息-摘要算法），即信息-摘要算法，可以将一个字符串，或文件，或压缩包，执行md5后，就可以生成一个固定长度为128bit的串。

2、用途
加密注册用户的密码。
网站用户上传图片 / 文件后，将MD5值作为文件名。（MD5可以保证唯一性）
key-value数据库中使用MD5值作为key。
比较两个文件是否相同。（在下载资源的时候，发现网站提供了MD5值，就是用来检测文件是否被篡改）

由于MD5模块在python3中被移除，在python3中使用hashlib模块进行md5操作
"""
import hashlib

def En_MD5(str):
    #创建md5对象
    md5 = hashlib.md5()
    #注意必须声明encode
    md5.update(str.encode("utf-8"))
    res = md5.hexdigest().upper()  #大写处理,返回摘要，作为十六进制数据字符串值
    return res



if __name__ == '__main__':
    str = "admin123"
    str_md5 = En_MD5(str)
    print("加密前为：",str)
    print("加密后为---：",str_md5)  #加密后为： 3a4ebf16a4795ad258e5408bae7be341



"""
四、 sha1加密
1、简介
SHA1的全称是Secure Hash Algorithm(安全哈希算法) 。SHA1基于MD5，加密后的数据长度更长，它对长度小于264的输入，产生长度为160bit的散列值。比MD5多32位,因此，比MD5更加安全，但SHA1的运算速度就比MD5要慢
"""
import hashlib
import os

def calculate_sha1(input_string):
    sha1_hash = hashlib.sha1()
    sha1_hash.update(input_string.encode('utf-8'))
    return sha1_hash.hexdigest()

if __name__ == '__main__':
    input_data = "admin123"
    sha1_hash = calculate_sha1(input_data)
    print("SHA-1 哈希值:", sha1_hash)



def generate_salt(length=8):
    # 生成随机的唯一salt值
    return os.urandom(length).hex()

def calculate_sha1_with_salt(input_string):
    # 生成唯一salt值
    salt = generate_salt()

    # 将salt和输入数据拼接
    salted_data = salt + input_string

    # 计算 SHA-1 哈希值
    sha1_hash = hashlib.sha1(salted_data.encode('utf-8')).hexdigest()
    # 返回哈希算法标识符、salt和最终的hash
    hash_algorithm_identifier = "SHA-1"
    final_hash_value = sha1_hash
    return hash_algorithm_identifier, salt, final_hash_value

if __name__ == '__main__':
    input_data = "admin123"
    identifier, salt_used, final_hash = calculate_sha1_with_salt(input_data)

    print("哈希算法标识符:", identifier)
    print("Salt:", salt_used)
    print("最终的哈希值:", final_hash)


"""
六、Python加密库PyCryptodome 
1、简介
PyCrypto是 Python 中密码学方面最有名的第三方软件包，2012年已停止。幸运的是，该项目的分支PyCrytodome 取代了 PyCrypto。

2、DES加密
(1)  简介
DES算法为密码体制中的对称密码体制，又被称为美国数据加密标准。DES是一个分组加密算法，典型的DES以64位为分组对数据加密，加密和解密用的是同一个算法。
安装和导入：
安装：pip install pyDes
导入：from pyDes import des,CBC,PAD_PKCS5
"""
from pyDes import des ,CBC,PAD_PKCS5
import binascii

#秘钥
KEY = 'keiHG$93'

def des_encrypt(s):
    """
    DES 加密
    s:原始字符串
    return:加密后字符串，16进制
    """
     #密码
    secret_key = KEY
     #偏移
    iv = secret_key
    #secret_key:加密秘钥， CBC:加密模式， iv:偏移， padmode:填充
    des_obj = des(secret_key,CBC,iv,pad=None,padmode=PAD_PKCS5)
    #返回字节
    secret_bytes = des_obj.encrypt(s,padmode=PAD_PKCS5)
    #返回为16进制
    return binascii.b2a_hex(secret_bytes)

def des_descrypt(s):
    """
    DES 解密
    s:加密后的16进制字符串
    return:解密后的字符串
    """
    secret_key = KEY
    iv = secret_key
    des_obj = des(secret_key,CBC,iv,pad=None,padmode=PAD_PKCS5)
    secret_str = des_obj.decrypt(binascii.a2b_hex(s),padmode=PAD_PKCS5)
    return secret_str

print(des_encrypt("ITester"))
print(des_descrypt("b248ebd299b31dd1"))



"""
AES加密
高级加密标准（Advanced Encryption Standard，缩写：AES），在密码学中又称Rijndael加密法。速度快，编码紧凑。 
"""
from Crypto.Cipher import AES
from Crypto import Random
from binascii import a2b_hex

data = "ITester软件测试小栈"
#秘钥必须为16（AES-128），24.32
key = b'this is a 16 key'

#生成长度等于AES块大小的不可重复秘钥向量
iv = Random.new().read(AES.block_size)
print(iv)

#使用key和iv初始化AES对象
mycapher = AES.new(key,AES.MODE_CFB,iv)
print(mycapher)
cip = mycapher.encrypt(data.encode())
#将iv加到加密的秘钥开头
ciptext = iv + cip
print(ciptext)

#解密需要key和iv 生成AES对象，取前16位是iv
mydecrypt = AES.new(key,AES.MODE_CFB,ciptext[:16])
#取后16位是秘钥
decrypetext = mydecrypt.decrypt(ciptext[16:])
print(decrypetext.decode())



"""
 RSA加密
1、简介
RSA加密算法是一种非对称加密算法， 使用openssl ，keytools等工具生成一对公私钥对，使用被公钥加密的数据可以使用私钥来解密。
"""
import rsa

#ras加密
def rsa_encrypt(str):
    #生成公钥、私钥
    (pubkey,privkey) = rsa.newkeys(512)
    print("公钥：",pubkey)
    print("私钥：",privkey)
    #明文编码格式
    connect = str.encode("utf-8")
    #公钥加密
    crypto = rsa.encrypt(connect,pubkey)
    return crypto,privkey


#rsa解密
def rsaDecrypt(str,privkey):
    #私钥解密
    connect = rsa.decrypt(str,privkey)
    con = connect.decode("utf-8")
    return con

(a,b) = rsa_encrypt("ITester软件测试小栈")
print("加密后密文：")
print(a)
connect = rsaDecrypt(a,b)
print(connect)

