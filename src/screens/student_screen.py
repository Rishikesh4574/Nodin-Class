import streamlit as st

from src.ui.style_base_layout import (
    style_background_dashboard,
    style_base_layout,
    style_student_screen,
)
from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from PIL import Image
from src.database.db import get_all_students, create_student
import numpy as np
import time 

def student_dashboard():
    st.header("DASHBOARD HERE")

def student_screen():

    style_background_dashboard()
    style_base_layout()
    style_student_screen()

    if "student_data" in st.session_state:
        student_dashboard()
        return

    with st.container(key="student_screen_wrapper"):
        with st.container(key="student_topbar"):
            c1, c2 = st.columns([1.6, 1], vertical_alignment="center")

            with c1:
                header_dashboard()

            with c2:
                if st.button("back to Home", type="secondary", key="loginbackbtn", shortcut="ctrl+backspace"):
                    st.session_state["login_type"] = None
                    st.rerun()

        st.markdown(
            '<h2 class="student-page-title">Login using FaceID</h2>',
            unsafe_allow_html=True,
        )
        photo_source = st.camera_input("Position your face in the center ")

        show_registeration = False
        if photo_source:
            img = np.array(Image.open(photo_source).convert("RGB"))

            with st.spinner("AI is scanning..."):
                from src.pipelines.face_pipeline import predict_attendence
                detected, all_ids, num_faces = predict_attendence(img)

                if num_faces == 0:
                    st.warning("Face not found")
                elif num_faces > 1:
                    st.warning("Multiple faces found")   
                else:
                    if detected:
                        student_id = list(detected.keys())[0]
                        all_students = get_all_students()

                        student = next((s for s in all_students if s.get("student_id") == student_id), None)

                        if student:
                            st.session_state.is_logged_in = True 
                            st.session_state.user_role = "student"
                            st.session_state.student_data = student
                            st.toast(f"Welcome back {student['name']}")
                            time.sleep(1)
                            st.rerun()
                    else:
                        st.info("Face not recognized! You might be a new student!")
                        show_registeration = True

        if show_registeration:
            with st.container(key="student_register_card", border=True):
                st.markdown(
                    '<h2 class="student-register-title">Register new Profile</h2>',
                    unsafe_allow_html=True,
                )
                new_name = st.text_input("Enter your name", placeholder="E.g Rishikesh Karale")
                st.markdown(
                    '<h3 class="student-voice-title">Optional : Voice Enrollment</h3>',
                    unsafe_allow_html=True,
                )
                st.info("Enroll your voice for voice-only attendance")

                audio_data = None
                try:
                    audio_data = st.audio_input("Record a short phrase like I am present, my name is Akash.")
                except Exception:
                    st.error("Audio data failed!")

                if st.button("Create Account", type="primary"):
                    if new_name:
                        with st.spinner("Creating profile.."):
                            from src.pipelines.face_pipeline import get_face_embedding, train_classifier
                            img = np.array(Image.open(photo_source).convert("RGB"))
                            encodings = get_face_embedding(img)
                            if encodings:
                                face_emb = encodings[0].tolist()

                                voice_emb = None
                                if audio_data:
                                    from src.pipelines.voice_pipeline import get_voice_embedding
                                    voice_emb = get_voice_embedding(audio_data.getvalue())

                                response_data = create_student(new_name, face_embedding=face_emb, voice_embedding=voice_emb)

                                if response_data:
                                    train_classifier()
                                    st.session_state.is_logged_in = True 
                                    st.session_state.user_role = "student"
                                    st.session_state.student_data = response_data[0]
                                    st.toast(f"Profile created! Hi {new_name}!")
                                    time.sleep(1)
                                    st.rerun()
                            else:
                                st.error("Could not capture your facial features for registration")
                    else:
                        st.warning("Please enter your name!")

        footer_dashboard()