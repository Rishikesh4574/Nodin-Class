import streamlit as st

def header_home():
    logo_url = 'https://i.ibb.co/S7c60HbT/logo.png'
    st.markdown(f"""
        <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; margin-bottom: 0px; margin-top: 0px;">
            <img src="{logo_url}" style="height: 150px; width: auto;"/>
            <h1 style='text-align: center; color:#E0E3FF; margin-top: -10px;'>NODIN<br/>CLASS</h1>
        </div>
    """, unsafe_allow_html=True)