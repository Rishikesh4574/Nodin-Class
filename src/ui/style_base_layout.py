import streamlit as st

def style_background_home():
    st.markdown("""
        <style>
            .stApp {
                background-color: #5865F2 !important;
            }

            .stApp div[data-testid="stColumn"] {
                background-color: #E0E3FF !important;
                padding: 1.2rem 2rem !important;
                border-radius: 5rem !important;
                display: flex !important;
                flex-direction: column !important;
                align-items: center !important;
                justify-content: flex-start !important;
            }

            /* Card heading (st.header -> h2): brand font, dark, centered */
            .stApp div[data-testid="stColumn"] h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                color: #1E1E2F !important;
                text-align: center !important;
                width: 100% !important;
                font-size: 2rem !important;
                margin-bottom: 0.4rem !important;
            }

            /* Center the image */
            .stApp div[data-testid="stColumn"] img {
                display: block !important;
                margin: 0 auto !important;
            }

            /* Center the button wrapper */
            .stApp div[data-testid="stColumn"] div[data-testid="stButton"] {
                display: flex !important;
                justify-content: center !important;
                width: 100% !important;
            }
        </style>
        """, unsafe_allow_html=True)

def style_background_dashboard():
    st.markdown("""
        <style>
            .stApp {
                background-color: #E0E3FF !important;
            }
        </style>
        """, unsafe_allow_html=True)

def style_base_layout():
    st.markdown("""
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis:YEAR@1979&display=swap');
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100..900&display=swap');

            #MainMenu, footer, header {
                visibility: hidden;
            }

            /* Hide only the anchor link icon on headings, never the text */
            .stApp h1 a, .stApp h2 a, .stApp h3 a {
                display: none !important;
            }

            .block-container {
                padding-top: 0.000001rem !important;
                max-width: 1000px !important;
            }

            /* Page title (the custom <h1> in header_home) */
            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2.5rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
                color: #E0E3FF !important;
            }

            h3, h4, p {
                font-family: 'Outfit', sans-serif !important;
            }

            /* Footer text — brand font, muted lavender, not default white */
            .nodin-footer {
                font-family: 'Outfit', sans-serif !important;
                color: rgba(224, 227, 255, 0.7) !important;
                font-weight: 600 !important;
            }

            button {
                border-radius: 1.5rem !important;
                background: #5865F2 !important;
                color: white !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: transform .25s ease-in-out !important;
            }

            button[kind="secondary"] {
                background: #EB459E !important;
            }

            button[kind="tertiary"] {
                background: black !important;
            }

            button:hover {
                transform: scale(1.05) !important;
            }
        </style>
        """, unsafe_allow_html=True)