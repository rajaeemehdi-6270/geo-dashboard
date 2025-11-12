
import streamlit as st
import pandas as pd
import plotly.express as px

# تنظیمات صفحه
st.set_page_config(page_title="📍 گزارش جغرافیایی", layout="wide")

st.title("📊 داشبورد تعاملی جغرافیایی از فایل اکسل")

# آپلود فایل
uploaded_file = st.file_uploader("فایل اکسل خود را بارگذاری کنید", type=["xlsx"])

if uploaded_file:
    # خواندن داده‌ها
    df = pd.read_excel(uploaded_file)
    st.success("✅ فایل با موفقیت بارگذاری شد!")
    st.write("پیش‌نمایش داده‌ها:")
    st.dataframe(df.head())

    # انتخاب ستون‌های مختصات
    lat_col = st.selectbox("ستون عرض جغرافیایی (Latitude):", df.columns)
    lon_col = st.selectbox("ستون طول جغرافیایی (Longitude):", df.columns)

    # انتخاب ستون‌های دیگر برای فیلتر
    filter_columns = [c for c in df.columns if c not in [lat_col, lon_col]]
    st.markdown("### 🔍 فیلتر داده‌ها بر اساس فیلدهای انتخابی")
    selected_filters = st.multiselect("ستون‌های قابل فیلتر:", filter_columns)

    filtered_df = df.copy()

    # ایجاد فیلتر برای هر ستون انتخاب‌شده
    for col in selected_filters:
        values = st.multiselect(f"مقادیر ستون **{col}**:", df[col].unique())
        if values:
            filtered_df = filtered_df[filtered_df[col].isin(values)]

    # نمایش داده‌های فیلترشده
    st.markdown("### 🧾 داده‌های فیلترشده")
    st.dataframe(filtered_df)

    # نمایش روی نقشه
    if not filtered_df.empty:
        st.markdown("### 🗺️ نمایش روی نقشه")
        fig = px.scatter_mapbox(
            filtered_df,
            lat=lat_col,
            lon=lon_col,
            color=selected_filters[0] if selected_filters else None,
            hover_data=filter_columns,
            zoom=5,
            height=600
        )
        fig.update_layout(mapbox_style="open-street-map")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("هیچ داده‌ای برای نمایش روی نقشه وجود ندارد.")
else:
    st.info("لطفاً ابتدا فایل اکسل خود را بارگذاری کنید.")
