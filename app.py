import streamlit as st
import pandas as pd

st.title("Sales Explorer")

@st.cache_data
def load_data():
    return pd.read_csv("sales.csv")

df = load_data()

# Remember how many times the user clicked the button
if "changes" not in st.session_state:
    st.session_state.changes = 0

region = st.sidebar.selectbox("Region", df["region"].unique())
min_revenue = st.sidebar.slider("Minimum revenue", 0, 200, 0)

filtered = df[(df["region"] == region) & (df["revenue"] >= min_revenue)]

tab1, tab2 = st.tabs(["Chart", "Table"])
with tab1:
    st.line_chart(filtered, x="month", y="revenue")
with tab2:
    st.dataframe(filtered)

col1, col2 = st.columns(2)
col1.metric("Total revenue", int(filtered["revenue"].sum()))
col2.metric("Rows shown", len(filtered))

if st.button("Count a click"):
    st.session_state.changes += 1
st.write("Button clicks so far:", st.session_state.changes)