import os #python 系统库
import config_data as config
import hashlib
from langchain_chroma import Chroma
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime
os.environ["DASHSCOPE_API_KEY"] = "sk-9ab4655116d446f3a5be43d3ef24d295"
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

class KnowledgeBaseService(object):#面向对象的类，用来封装 “知识库相关功能”
    def __init__(self):
        self.chroma = Chroma(
            collection_name=config.collection_name,    # 数据库的表名
            embedding_function=DashScopeEmbeddings(model="text-embedding-v4"),
            persist_directory=config.persist_directory,    # 数据库本地存储文件夹
        )    # 向量存储的实例 Chroma向量库对象
        self.spliter = RecursiveCharacterTextSplitter(# 文本分割器的对象
        chunk_size=config.chunk_size,       # 分割后的文本段最大长度
        chunk_overlap=config.chunk_overlap, # 连续文本段之间的字符重叠数量
        separators=config.separators,       # 自然段落划分的符号
        length_function=len,                 # 使用Python自带的len函数做长度统计的依据
        )                                       # 文本分割器的对象
    def upload_by_str(self, data: str, filename):
        """将传入的字符串，进行向量化，存入向量数据库中"""
        # 先得到传入字符串的md5值
        md5_hex = get_string_md5(data)

        if check_md5(md5_hex):
            return "[跳过]内容已经存在知识库中"

        if len(data) > config.max_split_char_number:
            knowledge_chunks: list[str] = self.spliter.split_text(data)
        else:
            knowledge_chunks = [data]

        metadata = {
            "source": filename,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S" ),
            "operator":"小胡",
        }

        self.chroma.add_texts(           # 内容就加载到向量库中了
            # iterable -> list \ tuple
            knowledge_chunks,
            metadatas=[metadata for _ in knowledge_chunks],
        )

        
        save_md5(md5_hex)

        return "[成功]内容已经成功载入向量库"
if __name__=='__main__':
    # r1=get_string_md5("你好")
    # r2=get_string_md5("你好")
    # print(r1)
    # print(r2)
    # save_md5("7eca689f0d3389d9dea66ae112e5cfd7")
    # print(check_md5("7eca689f0d3389d9dea66ae112e5cfd2"))
    service=KnowledgeBaseService()
    res=service.upload_by_str("hsy","testfile")
    print(res)

#chroma_db存的是 向量数据 文本分块内容 元数据  用户提问时，程序会去 chroma_db 里搜索匹配的文本，然后交给大模型生成回答。
#md5存的是文档,里面只存MD5字符串