import streamlit as st

def header_home():
    logo_url = 'https://i.ibb.co/S7c60HbT/logo.png'
    st.markdown(f"""
        <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; margin-bottom: 0px; margin-top: 0px;">
            <img src="{logo_url}" style="height: 150px; width: auto;"/>
            <h1 style='text-align: center; color:#E0E3FF; margin-top: -10px;'>NODIN<br/>CLASS</h1>
        </div>
    """, unsafe_allow_html=True)


def header_dashboard():
    logo_url = 'https://i.ibb.co/S7c60HbT/logo.png'
    st.markdown(f"""
        <div class="dashboard-header" style="display: flex; align-items: center; justify-content: center; gap: 12px; margin: 0;">
            <img src="{logo_url}" style="height: 74px; width: auto; display: block; flex-shrink: 0;"/>
            <h1 class="dashboard-title" style="text-align: left; margin: 0; padding: 0; line-height: 1.02;">NODIN<br/>CLASS</h1>
        </div>
    """, unsafe_allow_html=True)