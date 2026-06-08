import streamlit as st
from knowledge_base import KnowledgeBaseService
import time
#在rag文件夹里打开(不是data里)
#streamlit:WEB网页刷新一次/执行一次操作,代码重新执行一次,容易造成状态丢失(如下面打印文件数量)
st.title("知识库更新服务")
uploader=st.file_uploader(
    label="请上传txt文件",
    type=['txt'],
    accept_multiple_files=False, 
)
# count=0
# if "conter" not in st.session_state:
#     st.session_state["conter"]=0
if "service" not in st.session_state:
    st.session_state["service"]=KnowledgeBaseService()
if uploader is not None:
    file_name=uploader.name
    file_type=uploader.type
    file_size=uploader.size/1024 #B->KB
    st.subheader(f"文件名:{file_name}")
    st.write(f"格式:{file_type}|大小:{file_size:.2f}KB")#格式化输出

    #get_value 获取文件内容
    #字节数组 通过decode->utf 8
    text=uploader.getvalue().decode('utf-8')
    # st.write(text)
    with st.spinner("载入知识库中"):
        time.sleep(1)
        res=st.session_state["service"].upload_by_str(text,file_name)
        st.write(res)
    # st.session_state["conter"]+=1
    # print(f"打印了{st.session_state["conter"]}个文件")
# count+=1
# print(f"打印了{count}个文件")

