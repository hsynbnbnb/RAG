import streamlit as st
#在rag文件夹里打开(不是data里)
st.title("知识库更新服务")
uploader=st.file_uploader(
    label="请上传txt文件",
    type=['txt'],
    accept_multiple_files=False,
)

if uploader is not None:
    file_name=uploader.name
    file_type=uploader.type
    file_size=uploader.size/1024 #B->KB
    st.subheader(f"文件名:{file_name}")
    st.write(f"格式:{file_type}|大小:{file_size:.2f}KB")#格式化输出

    #get_value 获取文件内容
    #字节数组 通过decode->utf 8
    text=uploader.getvalue().decode('utf-8')
    st.write(text)