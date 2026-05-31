import os #python 系统库
import config_data as config
import hashlib
#false md5没有处理过 ,true 处理过
def check_md5(md5_str:str):
    if not os.path.exists(config.md5_path):#python 系统库专门判断文件存不存在
        open(config.md5_path)#未处理过则直接放入
        return False
    else:
        for line in open(config.md5_path,'r',encoding='utf-8').readlines():    
            line =line.strip() #去掉字符串前后的空格和回车
            if line==md5_str:
                return True
        return False

def save_md5(md5_str: str):
    """将传入的md5字符串，记录到文件内保存"""
    with open(config.md5_path, 'a', encoding="utf-8") as f:
        f.write(md5_str + '\n')
def get_string_md5(input_str: str, encoding='utf-8'):
    """将传入的字符串转换为md5字符串"""

    # 将字符串转换为bytes字节数组
    str_bytes = input_str.encode(encoding=encoding)

    # 创建md5对象
    md5_obj = hashlib.md5()           # 得到md5对象
    md5_obj.update(str_bytes)         # 更新内容（传入即将要转换的字节数组）
    md5_hex = md5_obj.hexdigest()     # 得到md5的十六进制字符串

    return md5_hex

if __name__=='__main__':
    # r1=get_string_md5("你好")
    # r2=get_string_md5("你好")
    # print(r1)
    # print(r2)
    save_md5("7eca689f0d3389d9dea66ae112e5cfd7")
    print(check_md5("7eca689f0d3389d9dea66ae112e5cfd2"))