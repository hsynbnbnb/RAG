import os
from langchain_chroma import Chroma
import config_data as config
os.environ["DASHSCOPE_API_KEY"] = "sk-9ab4655116d446f3a5be43d3ef24d295"

class VectorStoreService(object):
    def __init__(self, embedding):
        """
        :param embedding: 嵌入模型的传入
        """
        self.embedding = embedding

        self.vector_store = Chroma(
            collection_name=config.collection_name,
            embedding_function=self.embedding,#用于将文本转换为向量的函数（由传入的嵌入模型提供）
            persist_directory=config.persist_directory,
        )
    def get_retriever(self):
        """返回向量检索器，方便加入chain"""
        return self.vector_store.as_retriever(search_kwargs={"k": config.similarity_threshold})


if __name__ == '__main__':
    from langchain_community.embeddings import DashScopeEmbeddings
    retriever = VectorStoreService(DashScopeEmbeddings(model="text-embedding-v4")).get_retriever()
    res = retriever.invoke("我的体重180斤,尺码推荐")#返回document对象
    print(res)