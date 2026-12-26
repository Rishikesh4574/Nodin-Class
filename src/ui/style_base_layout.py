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
                padding-top: 0rem !important;
                max-width: 1000px !important;
            }
            .dashboard-title {
                color: #5865F2 !important;
            }

            /* Page title (the custom <h1> in header_home) */
            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2.5rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
                color: #E0E3FF;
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


def style_teacher_registration():
    st.markdown("""
        <style>
            .block-container:has(.st-key-teacher_form_wrapper),
            [data-testid="stMainBlockContainer"]:has(.st-key-teacher_form_wrapper) {
                display: flex !important;
                flex-direction: column !important;
                justify-content: center !important;
                min-height: 100vh !important;
                padding-top: 1.25rem !important;
                padding-bottom: 1.25rem !important;
            }

            .st-key-teacher_form_wrapper {
                box-sizing: border-box !important;
                margin-left: auto !important;
                margin-right: auto !important;
                max-width: 720px !important;
                width: 100% !important;
                gap: 0.9rem !important;
            }

            .st-key-teacher_form_wrapper > div[data-testid="stVerticalBlock"] {
                gap: 0.9rem !important;
            }

            .st-key-teacher_topbar div[data-testid="stHorizontalBlock"] {
                align-items: center !important;
            }

            .st-key-teacher_topbar div[data-testid="stMarkdown"] > div > div {
                justify-content: flex-start !important;
                width: 100% !important;
            }

            .st-key-teacher_topbar div[data-testid="stMarkdownContainer"] {
                margin-bottom: 0 !important;
            }

            .st-key-teacher_topbar .dashboard-header {
                display: flex !important;
                align-items: center !important;
                justify-content: flex-start !important;
                gap: 12px !important;
                margin: 0 !important;
            }

            .st-key-teacher_topbar .dashboard-header img {
                display: block !important;
                flex-shrink: 0 !important;
            }

            .st-key-teacher_topbar div[data-testid="stButton"] {
                display: flex !important;
                justify-content: flex-end !important;
            }

            .st-key-loginbackbtn button {
                font-size: 0.92rem !important;
                padding: 10px 22px !important;
                white-space: nowrap !important;
            }

            .st-key-loginbackbtn button p {
                margin: 0 !important;
                white-space: nowrap !important;
            }

            .st-key-teacher_topbar .dashboard-title {
                font-size: 2rem !important;
                line-height: 1.02 !important;
                margin: 0 !important;
                padding: 0 !important;
                text-align: left !important;
            }

            .st-key-teacher_form_wrapper .nodin-footer,
            .st-key-teacher_form_wrapper div[data-testid="stMarkdownContainer"] p.nodin-footer {
                color: #1E1E2F !important;
                font-size: 0.95rem !important;
                font-weight: 700 !important;
                margin: 1.5rem 0 0 !important;
            }

            .st-key-teacher_form_wrapper .teacher-form-title {
                color: #1E1E2F !important;
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 1.65rem !important;
                font-weight: 400 !important;
                line-height: 1.15 !important;
                margin: 0.45rem 0 2.15rem !important;
                padding: 0 !important;
                text-align: center !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] {
                margin-bottom: 0 !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] label {
                color: #2B2D42 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 0.88rem !important;
                font-weight: 500 !important;
                margin-bottom: 0.3rem !important;
                min-height: 0 !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] label p {
                margin: 0 !important;
            }

            /* Clean flat white/lavender input container — removes Streamlit dark outer background & border */
            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] div[data-testid="stTextInputRootElement"],
            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] div[data-baseweb="input"],
            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] div[data-baseweb="base-input"] {
                align-items: center !important;
                background-color: #F2F3FA !important;
                border: none !important;
                border-radius: 0.5rem !important;
                box-shadow: none !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] div[data-testid="stTextInputRootElement"]:focus-within,
            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
                border: none !important;
                box-shadow: 0 0 0 2px rgba(88, 101, 242, 0.35) !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] input {
                background-color: #F2F3FA !important;
                border: none !important;
                border-radius: 0.5rem !important;
                box-shadow: none !important;
                caret-color: #1E1E2F !important;
                color: #1E1E2F !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 0.95rem !important;
                min-height: 2.65rem !important;
                padding: 0.5rem 0.95rem !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] input::placeholder {
                color: #8E90A6 !important;
                opacity: 1 !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] [data-testid="InputInstructions"] {
                color: #77798B !important;
            }

            /* Sleek compact blue eye toggle pill tucked inside password inputs */
            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] div[data-testid="stTextInputRootElement"] > div:has(button),
            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] div[data-baseweb="input"] > div:has(button) {
                align-items: center !important;
                background-color: transparent !important;
                display: flex !important;
                padding-right: 0.35rem !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] button {
                align-items: center !important;
                background-color: #5865F2 !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: #FFFFFF !important;
                display: inline-flex !important;
                height: 1.95rem !important;
                justify-content: center !important;
                min-height: 1.95rem !important;
                padding: 0 0.95rem !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stTextInput"] button svg {
                color: #FFFFFF !important;
                fill: #FFFFFF !important;
                height: 1.1rem !important;
                width: 1.1rem !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stDivider"] {
                border-color: rgba(30, 30, 47, 0.14) !important;
                margin: 1rem 0 0.5rem !important;
            }

            .st-key-teacher_form_wrapper div[data-testid="stDivider"] hr,
            .st-key-teacher_form_wrapper hr {
                border-color: rgba(30, 30, 47, 0.14) !important;
                margin: 1rem 0 0.5rem !important;
            }

            .st-key-teacher_topbar button[kind="secondary"],
            .st-key-teacher_form_wrapper button[kind="secondary"] {
                background-color: #EB459E !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: white !important;
            }

            .st-key-teacher_form_wrapper button[kind="primary"] {
                background-color: #5865F2 !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: white !important;
            }

            .st-key-teacher_action_buttons button {
                font-size: 0.95rem !important;
                font-weight: 500 !important;
                min-height: 2.75rem !important;
                padding: 10px 20px !important;
            }

            .block-container:has(.st-key-teacher_dashboard_wrapper),
            [data-testid="stMainBlockContainer"]:has(.st-key-teacher_dashboard_wrapper) {
                padding-top: 2rem !important;
                padding-bottom: 1.5rem !important;
            }

            .st-key-teacher_dashboard_wrapper {
                box-sizing: border-box !important;
                margin-left: auto !important;
                margin-right: auto !important;
                max-width: 820px !important;
                width: 100% !important;
                gap: 1.15rem !important;
            }

            .st-key-teacher_dashboard_wrapper > div[data-testid="stVerticalBlock"] {
                gap: 1.15rem !important;
            }

            .st-key-teacher_dashboard_topbar .dashboard-header {
                align-items: center !important;
                display: flex !important;
                gap: 12px !important;
                justify-content: flex-start !important;
                margin: 0 !important;
            }

            .st-key-teacher_dashboard_topbar .dashboard-header img {
                display: block !important;
                flex-shrink: 0 !important;
                height: 74px !important;
            }

            .st-key-teacher_dashboard_topbar .dashboard-title {
                font-size: 2rem !important;
                line-height: 1.02 !important;
                margin: 0 !important;
                padding: 0 !important;
                text-align: left !important;
            }

            .st-key-teacher_dashboard_topbar .teacher-dashboard-welcome {
                color: #2B2D42 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 1.7rem !important;
                font-weight: 500 !important;
                line-height: 1.2 !important;
                margin: 0 0 0.75rem !important;
                padding: 0 !important;
                text-align: left !important;
            }

            .st-key-teacher_dashboard_topbar div[data-testid="stButton"] {
                display: flex !important;
                justify-content: flex-start !important;
            }

            .st-key-teacher_dashboard_topbar button[kind="secondary"] {
                background-color: #EB459E !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: #FFFFFF !important;
                font-size: 0.92rem !important;
                padding: 10px 22px !important;
            }

            .st-key-teacher_dashboard_wrapper .teacher-section-title {
                color: #2B2D42 !important;
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 1.65rem !important;
                font-weight: 400 !important;
                line-height: 1.15 !important;
                margin: 0 !important;
                padding: 0 !important;
                text-align: left !important;
            }

            .st-key-teacher_dashboard_wrapper div[data-testid="stSelectbox"] label {
                color: #2B2D42 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 0.88rem !important;
                font-weight: 500 !important;
                margin-bottom: 0.3rem !important;
            }

            .st-key-teacher_dashboard_wrapper div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
                background-color: #F2F3FA !important;
                border: none !important;
                border-radius: 0.5rem !important;
                color: #1E1E2F !important;
                font-family: 'Outfit', sans-serif !important;
            }

            .st-key-teacher_dashboard_wrapper div[data-testid="stDivider"] hr,
            .st-key-teacher_dashboard_wrapper hr {
                border-color: rgba(30, 30, 47, 0.14) !important;
                margin: 0.25rem 0 0.5rem !important;
            }

            .st-key-teacher_dashboard_wrapper button[kind="primary"] {
                background-color: #5865F2 !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: #FFFFFF !important;
                font-weight: 500 !important;
                padding: 10px 20px !important;
            }

            .st-key-teacher_dashboard_wrapper button[kind="secondary"] {
                background-color: #EB459E !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: #FFFFFF !important;
                font-weight: 500 !important;
                padding: 10px 20px !important;
            }

            .st-key-teacher_dashboard_wrapper button[kind="tertiary"] {
                background-color: #000000 !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: #FFFFFF !important;
                font-weight: 500 !important;
                padding: 10px 20px !important;
            }

            .st-key-teacher_dashboard_wrapper button:disabled {
                opacity: 0.5 !important;
            }

            .st-key-teacher_dashboard_wrapper .nodin-footer,
            .st-key-teacher_dashboard_wrapper div[data-testid="stMarkdownContainer"] p.nodin-footer {
                color: #1E1E2F !important;
                font-size: 0.95rem !important;
                font-weight: 700 !important;
                margin: 1.25rem 0 0 !important;
            }
        </style>
        """, unsafe_allow_html=True)


def style_student_screen():
    st.markdown("""
        <style>
            .block-container:has(.st-key-student_screen_wrapper),
            [data-testid="stMainBlockContainer"]:has(.st-key-student_screen_wrapper) {
                display: flex !important;
                flex-direction: column !important;
                justify-content: flex-start !important;
                min-height: 100vh !important;
                padding-top: 1.25rem !important;
                padding-bottom: 1.25rem !important;
            }

            .st-key-student_screen_wrapper {
                box-sizing: border-box !important;
                gap: 0.85rem !important;
                margin-left: auto !important;
                margin-right: auto !important;
                max-width: 640px !important;
                width: 100% !important;
            }

            .st-key-student_screen_wrapper > div[data-testid="stVerticalBlock"] {
                gap: 0.85rem !important;
            }

            /* Topbar: matches teacher screen header + back button alignment */
            .st-key-student_topbar div[data-testid="stHorizontalBlock"] {
                align-items: center !important;
            }

            .st-key-student_topbar div[data-testid="stMarkdown"] > div > div {
                justify-content: flex-start !important;
                width: 100% !important;
            }

            .st-key-student_topbar div[data-testid="stMarkdownContainer"] {
                margin-bottom: 0 !important;
            }

            .st-key-student_topbar .dashboard-header {
                align-items: center !important;
                display: flex !important;
                gap: 12px !important;
                justify-content: flex-start !important;
                margin: 0 !important;
            }

            .st-key-student_topbar .dashboard-header img {
                display: block !important;
                flex-shrink: 0 !important;
                height: 66px !important;
            }

            .st-key-student_topbar .dashboard-title {
                font-size: 1.85rem !important;
                line-height: 1.02 !important;
                margin: 0 !important;
                padding: 0 !important;
                text-align: left !important;
            }

            .st-key-student_topbar div[data-testid="stButton"] {
                display: flex !important;
                justify-content: flex-end !important;
            }

            .st-key-student_topbar button[kind="secondary"] {
                background-color: #EB459E !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: white !important;
            }

            .st-key-student_topbar .st-key-loginbackbtn button {
                font-size: 0.9rem !important;
                padding: 10px 20px !important;
                white-space: nowrap !important;
            }

            .st-key-student_topbar .st-key-loginbackbtn button p {
                margin: 0 !important;
                white-space: nowrap !important;
            }

            /* Page & card headings — dark text visible on #E0E3FF */
            .st-key-student_screen_wrapper .student-page-title {
                color: #2B2D42 !important;
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 1.65rem !important;
                font-weight: 400 !important;
                line-height: 1.15 !important;
                margin: 0.25rem 0 0.5rem !important;
                padding: 0 !important;
                text-align: center !important;
            }

            .st-key-student_register_card {
                background-color: transparent !important;
                border: 1px solid rgba(30, 30, 47, 0.14) !important;
                border-radius: 0.75rem !important;
                box-shadow: none !important;
                gap: 0.75rem !important;
                padding: 1.25rem 1.5rem !important;
            }

            .st-key-student_register_card > div[data-testid="stVerticalBlock"] {
                gap: 0.75rem !important;
            }

            .st-key-student_register_card .student-register-title {
                color: #2B2D42 !important;
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 1.55rem !important;
                font-weight: 400 !important;
                line-height: 1.15 !important;
                margin: 0 0 0.25rem !important;
                padding: 0 !important;
                text-align: left !important;
            }

            .st-key-student_register_card .student-voice-title {
                color: #2B2D42 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 1.3rem !important;
                font-weight: 700 !important;
                line-height: 1.25 !important;
                margin: 0.4rem 0 0.15rem !important;
                padding: 0 !important;
                text-align: left !important;
            }

            /* Widget labels (camera, name input, audio recorder) */
            .st-key-student_screen_wrapper div[data-testid="stCameraInput"] label,
            .st-key-student_screen_wrapper div[data-testid="stTextInput"] label,
            .st-key-student_screen_wrapper div[data-testid="stAudioInput"] label,
            .st-key-student_screen_wrapper label[data-testid="stWidgetLabel"] {
                color: #2B2D42 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 0.88rem !important;
                font-weight: 500 !important;
                margin-bottom: 0.3rem !important;
                min-height: 0 !important;
            }

            .st-key-student_screen_wrapper label[data-testid="stWidgetLabel"] p {
                color: #2B2D42 !important;
                margin: 0 !important;
            }

            /* Camera input: sized to fit with Take Photo button + footer on one screen */
            .st-key-student_screen_wrapper div[data-testid="stCameraInput"] {
                margin-left: auto !important;
                margin-right: auto !important;
                max-width: 560px !important;
                width: 100% !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stCameraInput"] video,
            .st-key-student_screen_wrapper div[data-testid="stCameraInput"] img {
                max-height: 390px !important;
                object-fit: cover !important;
                width: 100% !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stCameraInputWebcam"],
            .st-key-student_screen_wrapper div[data-testid="stCameraInput"] > div {
                border: none !important;
                border-radius: 0.5rem !important;
                box-shadow: none !important;
                overflow: hidden !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stCameraInput"] button {
                background-color: #5865F2 !important;
                border: none !important;
                color: #FFFFFF !important;
                font-family: 'Outfit', sans-serif !important;
                font-weight: 500 !important;
            }

            /* Clean flat light text input — matches teacher registration screen */
            .st-key-student_screen_wrapper div[data-testid="stTextInput"] {
                margin-bottom: 0 !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stTextInput"] div[data-testid="stTextInputRootElement"],
            .st-key-student_screen_wrapper div[data-testid="stTextInput"] div[data-baseweb="input"],
            .st-key-student_screen_wrapper div[data-testid="stTextInput"] div[data-baseweb="base-input"] {
                align-items: center !important;
                background-color: #F2F3FA !important;
                border: none !important;
                border-radius: 0.5rem !important;
                box-shadow: none !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stTextInput"] div[data-testid="stTextInputRootElement"]:focus-within,
            .st-key-student_screen_wrapper div[data-testid="stTextInput"] div[data-baseweb="input"]:focus-within {
                border: none !important;
                box-shadow: 0 0 0 2px rgba(88, 101, 242, 0.35) !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stTextInput"] input {
                background-color: #F2F3FA !important;
                border: none !important;
                border-radius: 0.5rem !important;
                box-shadow: none !important;
                caret-color: #1E1E2F !important;
                color: #1E1E2F !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 0.95rem !important;
                min-height: 2.65rem !important;
                padding: 0.5rem 0.95rem !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stTextInput"] input::placeholder {
                color: #8E90A6 !important;
                opacity: 1 !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stTextInput"] [data-testid="InputInstructions"] {
                color: #77798B !important;
            }

            /* Clean flat light audio recorder — replaces dark mode black bar */
            .st-key-student_screen_wrapper div[data-testid="stAudioInput"] > div:not(:has(label)),
            .st-key-student_screen_wrapper div[data-testid="stAudioInput"] > div:last-child,
            .st-key-student_screen_wrapper div[data-testid="stAudioInput"] div[data-testid="stAudioInputWaveContainer"],
            .st-key-student_screen_wrapper div[data-testid="stAudioInput"] div[class*="AudioInput"] {
                background-color: #F2F3FA !important;
                border: none !important;
                border-radius: 0.5rem !important;
                box-shadow: none !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAudioInput"] span,
            .st-key-student_screen_wrapper div[data-testid="stAudioInput"] time,
            .st-key-student_screen_wrapper div[data-testid="stAudioInput"] [data-testid="stAudioInputWaveTimeDisplay"] {
                color: #6E7185 !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAudioInput"] button {
                background-color: #5865F2 !important;
                border: none !important;
                border-radius: 999px !important;
                color: #FFFFFF !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAudioInput"] button svg {
                color: #FFFFFF !important;
                fill: #FFFFFF !important;
            }

            /* Soft light alert banners — replaces dark mode black/navy boxes */
            .st-key-student_screen_wrapper div[data-testid="stAlert"] {
                border: none !important;
                border-radius: 0.5rem !important;
                box-shadow: none !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAlertContainer"],
            .st-key-student_screen_wrapper div[data-testid="stAlert"] > div {
                border: none !important;
                border-radius: 0.5rem !important;
                box-shadow: none !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAlert"]:has(div[data-testid="stAlertContentInfo"]),
            .st-key-student_screen_wrapper div[data-testid="stAlertContentInfo"] {
                background-color: rgba(88, 101, 242, 0.12) !important;
                color: #2B50A1 !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAlertContentInfo"] p,
            .st-key-student_screen_wrapper div[data-testid="stAlertContentInfo"] {
                color: #2B50A1 !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAlert"]:has(div[data-testid="stAlertContentWarning"]),
            .st-key-student_screen_wrapper div[data-testid="stAlertContentWarning"] {
                background-color: rgba(245, 158, 11, 0.15) !important;
                color: #92400E !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAlertContentWarning"] p {
                color: #92400E !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAlert"]:has(div[data-testid="stAlertContentError"]),
            .st-key-student_screen_wrapper div[data-testid="stAlertContentError"] {
                background-color: rgba(239, 68, 68, 0.12) !important;
                color: #991B1B !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAlertContentError"] p {
                color: #991B1B !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAlert"]:has(div[data-testid="stAlertContentSuccess"]),
            .st-key-student_screen_wrapper div[data-testid="stAlertContentSuccess"] {
                background-color: rgba(16, 185, 129, 0.14) !important;
                color: #065F46 !important;
            }

            .st-key-student_screen_wrapper div[data-testid="stAlertContentSuccess"] p {
                color: #065F46 !important;
            }

            /* Primary Create Account button */
            .st-key-student_register_card button[kind="primary"] {
                background-color: #5865F2 !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: #FFFFFF !important;
                font-weight: 500 !important;
                padding: 10px 24px !important;
            }

            /* Footer: dark bold readable text on #E0E3FF */
            .st-key-student_screen_wrapper .nodin-footer,
            .st-key-student_screen_wrapper div[data-testid="stMarkdownContainer"] p.nodin-footer {
                color: #1E1E2F !important;
                font-size: 0.95rem !important;
                font-weight: 700 !important;
                margin: 0.85rem 0 0 !important;
            }

            /* Student Dashboard layout & sizing */
            .block-container:has(.st-key-student_dashboard_wrapper),
            [data-testid="stMainBlockContainer"]:has(.st-key-student_dashboard_wrapper) {
                padding-top: 2rem !important;
                padding-bottom: 1.5rem !important;
            }

            .st-key-student_dashboard_wrapper {
                box-sizing: border-box !important;
                margin-left: auto !important;
                margin-right: auto !important;
                max-width: 820px !important;
                width: 100% !important;
                gap: 1.25rem !important;
            }

            .st-key-student_dashboard_wrapper > div[data-testid="stVerticalBlock"] {
                gap: 1.25rem !important;
            }

            .st-key-student_dashboard_topbar .dashboard-header {
                align-items: center !important;
                display: flex !important;
                gap: 12px !important;
                justify-content: flex-start !important;
                margin: 0 !important;
            }

            .st-key-student_dashboard_topbar .dashboard-header img {
                display: block !important;
                flex-shrink: 0 !important;
                height: 74px !important;
            }

            .st-key-student_dashboard_topbar .dashboard-title {
                font-size: 2rem !important;
                line-height: 1.02 !important;
                margin: 0 !important;
                padding: 0 !important;
                text-align: left !important;
            }

            .st-key-student_dashboard_topbar .student-dashboard-welcome {
                color: #2B2D42 !important;
                font-family: 'Outfit', sans-serif !important;
                font-size: 1.7rem !important;
                font-weight: 500 !important;
                line-height: 1.2 !important;
                margin: 0 0 0.75rem !important;
                padding: 0 !important;
                text-align: left !important;
            }

            .st-key-student_dashboard_topbar div[data-testid="stButton"] {
                display: flex !important;
                justify-content: flex-start !important;
            }

            .st-key-student_dashboard_topbar button[kind="secondary"] {
                background-color: #EB459E !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: #FFFFFF !important;
                font-size: 0.92rem !important;
                padding: 10px 22px !important;
            }

            .st-key-student_dashboard_wrapper .student-enrolled-title {
                color: #2B2D42 !important;
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 1.65rem !important;
                font-weight: 400 !important;
                line-height: 1.15 !important;
                margin: 0 !important;
                padding: 0 !important;
                text-align: left !important;
            }

            .st-key-student_dashboard_wrapper button[kind="primary"] {
                background-color: #5865F2 !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: #FFFFFF !important;
                font-weight: 500 !important;
                padding: 10px 22px !important;
            }

            .st-key-student_dashboard_wrapper div[data-testid="stDivider"] hr,
            .st-key-student_dashboard_wrapper hr {
                border-color: rgba(30, 30, 47, 0.14) !important;
                margin: 0.25rem 0 0.5rem !important;
            }

            .st-key-student_dashboard_wrapper button[kind="tertiary"] {
                background-color: #000000 !important;
                border: none !important;
                border-radius: 1.5rem !important;
                color: #FFFFFF !important;
                font-weight: 500 !important;
                padding: 10px 20px !important;
            }

            .st-key-student_dashboard_wrapper .nodin-footer,
            .st-key-student_dashboard_wrapper div[data-testid="stMarkdownContainer"] p.nodin-footer {
                color: #1E1E2F !important;
                font-size: 0.95rem !important;
                font-weight: 700 !important;
                margin: 1.25rem 0 0 !important;
            }
        </style>
        """, unsafe_allow_html=True)
