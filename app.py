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
import streamlit as st

# Tạo 3 cột cạnh nhau
col1, col2, col3 = st.columns(3)

# Điền dữ liệu vào từng cột
with col1:
    st.metric(label="Công cụ nhanh nhất", value="Polars", delta="3.14x Pandas")
with col2:
    st.metric(label="Thời gian (Polars)", value="0.112s")
with col3:
    st.metric(label="Công cụ chậm nhất", value="Ray Data", delta="-11.7s", delta_color="inverse")

st.sidebar.header("Tùy chỉnh biểu đồ")

# Tạo một hộp chọn (Selectbox) hoặc chọn nhiều (Multiselect)
selected_tools = st.sidebar.multiselect(
    "Chọn các công cụ để so sánh:",
    options=df["Tool"].unique(),
    default=df["Tool"].unique() # Mặc định chọn tất cả
)

# Lọc dataframe dựa trên lựa chọn
df_filtered = df[df["Tool"].isin(selected_tools)]

# Hiển thị lại bảng dựa trên dữ liệu đã lọc
st.dataframe(df_filtered)

if st.button('Hiển thị/Ẩn thông tin chi tiết về hệ thống'):
    st.write("""
    * CPU cores: 2
    * Nền tảng: Linux-6.6.122+-x86_64-with-glibc2.35
    * Số lần chạy benchmark: 3
    """)

# Biểu đồ cột có sẵn của Streamlit
st.subheader("Biểu đồ cột tốc độ thực thi (Streamlit Native)")
st.bar_chart(data=df.set_index('Tool')['Median_s'])
