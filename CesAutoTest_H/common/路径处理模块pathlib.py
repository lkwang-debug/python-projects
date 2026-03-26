# -*- coding:utf-8 -*-
# @Author: Huangzk
# @Time: 2023/11/7 16:46
# @File: 路径处理模块pathlib.py
"""
pathlib的常用用法
"""
import os
import pathlib
from pathlib import Path

# 获取当前工作目录的路径
current_path = Path.cwd()
print(current_path)

#获取当前文件的相对路径
path = Path(__file__)                  # 获取当前文件的相对路径
basepath = Path().resolve()            # 获取当前文件的绝对路径

#获取文件绝对路径
file_path = Path("boss_api_Room_testcase.xlsx")
file_dir = file_path.resolve()
print(file_dir)
#获取目录的绝对路径
dir_path = Path("base")
base_dir = dir_path.resolve()
print(base_dir)

# 获取目录的根路径
Base_dir = Path("/common")
Base_path = Base_dir.anchor
print(Base_path)


# 获取文件的根路径
file_path = Path("boss_api_Room_testcase.xlsx")
root_path = file_path.anchor
print(root_path)

# Path.joinpath(other)：other可以是字符串、Path对象或者是多个这样的参数
# 连接两个路径
path1 = Path('/home')
path2 = Path('user')
joined_path = path1.joinpath(path2)
print(joined_path)   #输出结果：\home\user
# 连接三个路径
path3 = Path('dir')
joined_path = path1.joinpath(path2,path3)
print(joined_path)  #输出结果：/home/user/dir
# 使用字符串连接路径
joined_path = path1.joinpath('user', 'dir')
print(joined_path)  #输出结果： /home/user/dir

"""
Path.is_absolute()：判断路径是否是绝对路径。
Path.is_absolute() 方法是用来判断路径是否是绝对路径。如果是绝对路径，则返回 True，否则返回 False
"""
# 创建一个相对路径
relative_path = Path("dir/file.txt")

# 创建一个绝对路径
absolute_path = Path("/home/user/dir/file.txt")

# 判断路径是否是绝对路径
print(relative_path.is_absolute()) # False
print(absolute_path.is_absolute())  # True


"""
Path.is_file()：判断路径是否是一个文件。
Path.is_file()方法用于判断一个路径是否是一个文件，如果是则返回True，否则返回False。
"""
p = Path('zqw.txt')
print(p.is_file())  # True

"""
Path.is_dir()：判断路径是否是一个目录。
"""
p = Path('/path/to/my/dir')
if p.is_dir():
    print(f"{p} is a directory.")
else:
    print(f"{p} is not a directory.")


"""
Path.exists()：判断路径是否存在。
Path.exists() 方法可以用来判断一个路径是否存在，如果存在则返回 True，否则返回 False。
"""

file_path = Path('zqw.xlsx')
if file_path.exists():
    print(f'{file_path} exists!')
else:
    print(f'{file_path} does not exist.')

# 判断目录是否存在
dir_path = Path('file_1.py')
if dir_path.exists():
    print(f'{dir_path} exists!')
else:
    print(f'{dir_path} does not exist.')

"""
Path.mkdir()：创建目录
"""
# 当前路径下创建目录
p = Path("mydir")
p.mkdir()

# 若该路径下已经存在同名的目录，则会抛出一个 FileExistsError 异常。
p = Path("mydir")
p.mkdir(exist_ok=True)

"""
Path.rmdir()：删除目录
Path.rmdir() 方法用于删除目录，但前提是该目录必须为空目录，否则会抛出OSError异常
"""
p = Path("mydir")
p.rmdir()

"""
Path.touch()：创建文件
Path.touch() 方法用于创建一个空文件，如果文件已经存在则更新文件的修改时间
"""
path = Path("example.txt")
path.touch()

"""
Path.unlink()：删除文件
Path.unlink()方法用于删除文件。调用该方法会直接删除指定路径下的文件，如果路径下不存在该文件，则会抛出FileNotFoundError异常。
"""
p = Path('zqw.txt')
p.unlink()  # 删除文件

# 删除一个不存在的文件，会抛出FileNotFoundError
p = Path('no.txt')
p.unlink()

"""
Path.glob(pattern)：查找符合模式的路径。
Path.glob(pattern) 方法可以根据指定的模式匹配出符合条件的文件路径
"""

# 获取当前目录下所有文件
current_dir = Path('.')
for file_path in current_dir.glob('*'):
    print(file_path)

# 获取当前目录及其子目录下所有 py 文件
for file_path in current_dir.glob('**/*.py'):
    print(file_path)
# '*' 表示匹配所有文件， '**' 表示递归地匹配子目录。 *.py 表示匹配所有扩展名为 .py 的文件。


"""
Path.relative_to(other)：获取相对于其他路径的相对路径
"""
# 假设当前路径为 /home/user/myproject，other 为 /home/user
p = Path('/home/user/myproject')

# 获取相对于 /home/user 的相对路径
relative_path = p.relative_to('/home/user')
print(relative_path)  # 输出 myproject


"""
Path.parts：获取路径的各个部分，返回一个元组。
"""
path = Path('/Users/username/Documents/test.txt')
print(path.parts)   #输出结果：('/', 'Users', 'username', 'Documents', 'test.txt')


"""
Path.parent：获取路径的父路径
"""
path = Path('/Users/john/Documents/file.txt')
parent_path = path.parent
print(parent_path)  # 输出结果：/Users/john/Documents

"""
Path.name：获取路径的文件名或者目录名
如果路径表示的是文件，则返回文件名（包括扩展名）
如果路径表示的是目录，则返回目录名
"""
p = Path('/path/to/file.txt')
print(p.name)  # 输出：file.txt

p = Path('/path/to/directory')
print(p.name)  # 输出：directory



"""
Path.stem：获取路径的文件名或者目录名（不包含后缀）
可以使用Path.stem属性获取路径的文件名或目录名（不包含后缀）
"""
p = Path('/path/to/myfile.txt')
print(p.stem)  # 输出 myfile

# 如果路径最后一个部分没有扩展名，则返回整个最后一个部分作为文件名或目录名
p = Path('/path/to/mydir')
print(p.stem)  # 输出 mydir


"""
Path.suffix：获取路径的后缀名。
"""
p = Path('example.txt')
print(p.suffix)   #输出结果：.txt



"""
Path.with_name(name)：修改路径的文件名或者目录名
"""
# 修改文件名
path = Path('test.txt')
path.rename('new_test.txt')  # 将test.txt重命名为new_test.txt
# 修改路径名
path = Path('/path/to/dir')
path.rename('/path/to/new_dir')  # 将dir重命名为new_dir

