import streamlit as st
import pandas as pd

st.title("تنظيم معاملات المكيفات")

name = st.text_input ("اسم الزبون الرباعي")
branch = st.text_input("رقم الهاتف")
ac_type = st.text_input("ونوع المكيف")
ton = st.number_input("كم طن", min_value=0.5, step=0.5)
payment = st.selectbox("طريقة الدفع", ["كاش", "شيك", "تحويل بنكي", "أقساط"])
collected = st.selectbox("تم التحصيل؟", ["لا", "نعم"])
installed = st.selectbox("هل تم التركيب؟", ["لا", "نعم"])


if "data" not in st.session_state:
    st.session_state.data = []

if st.button("إضافة"):
    st.session_state.data.append([name, branch, ac_type, ton, payment, collected, amount])

df = pd.DataFrame(st.session_state.data, columns=["اسم الزبون", "الفرع", "نوع المكيف", "كم طن", "طريقة الدفع", "تم التحصيل", "المبلغ المحصل"])
st.table(df)