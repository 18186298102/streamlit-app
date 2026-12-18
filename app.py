import streamlit as st
import pandas as pd

st.set_page_config(page_title="简易数据分析工具", layout="wide")
st.title("简易数据分析工具")
st.subheader("上传 CSV 表格，查看数据统计与折线图")

uploaded = st.file_uploader("上传你的数据表格（CSV）", type=["csv"])

if uploaded is not None:
    df = pd.read_csv(uploaded)
else:
    st.info("未上传文件，下面展示内置示例数据。")
    df = pd.DataFrame({
        "月份": [f"{i}月" for i in range(1, 13)],
        "数值A": [12, 15, 14, 18, 20, 22, 19, 25, 24, 28, 30, 32],
        "数值B": [8, 10, 9, 13, 15, 14, 17, 18, 20, 22, 21, 25],
    })

st.write("### 数据预览")
st.dataframe(df, use_container_width=True)

st.write("### 描述统计")
st.write(df.describe())

numeric_cols = df.select_dtypes(include=["number"]).columns
if len(numeric_cols) > 0:
    st.write("### 折线图")
    st.line_chart(df[numeric_cols])
else:
    st.warning("当前数据中没有可绘图的数值列。")
