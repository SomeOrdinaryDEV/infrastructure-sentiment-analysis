import streamlit as st
import pandas as pd
import numpy as np


if "init" not in st.session_state:
    st.session_state.chart_data = pd.DataFrame(
        np.random.randn(20, 3), columns=["a", "b", "c"]
    )
    st.session_state.map_data = pd.DataFrame(
        np.random.randn(1000, 2) / [50, 50] + [37.76, -122.4],
        columns=["lat", "lon"],
    )
    st.session_state.init = True



pages = [
    st.Page(
        "home.py",
        title="Home",
        icon=":material/home:"
    ),
    st.Page(
        "data.py",
        title="Data",
        icon=":material/table:"
    ),
    st.Page(
        "charts.py",
        title="Charts",
        icon=":material/insert_chart:"
    ),
    st.Page(
        "information.py",
        title="Information",
        icon=":material/image:"
    ),
    st.Page(
        "chat.py",
        title="Chat",
        icon=":material/chat:"
    ),
]

page = st.navigation(pages)
page.run()

with st.sidebar.container(height=310):
    st.page_link("home.py", label="Experiential Learning", icon=":material/home:")
    st.write("Welcome to our experiential learning project!")
    st.write(
        "Input public infrasturcture projects and get comprehensive research reports, data visualizations, and interactive chatbots. \n "
    )


#Footnote & EY image
st.sidebar.caption(
    "This application was made at RVCE, by Shrinivas, Siddharth, Apoorv and Sushant, in 2026"
)
