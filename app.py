import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Big Data Benchmark", layout="wide")

st.title("Phân Tích Dữ Liệu Kinh Doanh VớI Big Data")
st.header("Kết quả so sánh hiệu năng các công cụ Big Data")

# Đọc dữ liệu từ file CSV
df = pd.read_csv("bigdata_parquet_benchmark_results.csv")

# Hiển thị bảng kết quả
st.subheader("Bảng Xếp Hạng Thời Gian Thực Thi (Median)")
st.dataframe(df)

# Vẽ biểu đồ
st.subheader("Biểu Đồ So Sánh Thời Gian Thực Thi")
fig, ax = plt.subplots(figsize=(10, 6))

# Sắp xếp lại dữ liệu để biểu đồ hiển thị thanh dài nhất ở dưới cùng (giống Colab)
df_sorted = df.sort_values("Median_s", ascending=False)

bars = ax.barh(df_sorted["Tool"], df_sorted["Median_s"])
ax.set_xlabel("Median execution time (seconds)")
ax.set_ylabel("Big Data tool")
ax.set_title("Parquet Big Data Processing Performance")

# Hiển thị số giây trên mỗi thanh
for bar in bars:
    width = bar.get_width()
    ax.text(width, bar.get_y() + bar.get_height()/2, f' {width:.3f}s', va='center')

st.pyplot(fig)