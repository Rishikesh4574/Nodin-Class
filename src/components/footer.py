import streamlit as st

def footer_home():
    st.markdown(f"""
        <div style="display: flex; margin-top: 0.8rem; gap:6px; justify-content: center; align-items: center; flex-direction: column; margin-bottom: 0.5rem;">
            <p class="nodin-footer">Created with ❤️ by Rishikesh Karale</p>
        </div>
    """, unsafe_allow_html=True)