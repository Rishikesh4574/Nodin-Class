import html

import streamlit as st

from src.components.footer import footer_dashboard
from src.components.header import header_dashboard
from src.database.db import (
    check_teacher_exists,
    create_teacher,
    teacher_login,
)
from src.ui.style_base_layout import (
    style_background_dashboard,
    style_base_layout,
    style_teacher_registration,
)


def teacher_dashboard():
    style_background_dashboard()
    style_base_layout()
    style_teacher_registration()

    if st.session_state.get("teacher_welcome_toast"):
        st.toast(st.session_state.pop("teacher_welcome_toast"), icon=":material/check_circle:")

    teacher_data = st.session_state.teacher_data
    teacher_name = html.escape(str(teacher_data.get("name", teacher_data.get("username", ""))))

    with st.container(key="teacher_dashboard_wrapper"):
        st.markdown(
            f'<h2 class="teacher-dashboard-title">Welcome, {teacher_name}</h2>',
            unsafe_allow_html=True,
        )


def login_teacher(username, password):
    if not username or not password:
        return False

    teacher = teacher_login(username, password)

    if teacher:
        st.session_state.user_role = "teacher"
        st.session_state.teacher_data = teacher
        st.session_state.is_logged_in = True
        return True
    return False


def teacher_screen():
    if (
        st.session_state.get("is_logged_in")
        and st.session_state.get("user_role") == "teacher"
        and st.session_state.get("teacher_data")
    ):
        teacher_dashboard()
        return

    if "teacher_auth_mode" not in st.session_state:
        st.session_state["teacher_auth_mode"] = "register"

    style_background_dashboard()
    style_base_layout()
    style_teacher_registration()

    with st.container(key="teacher_form_wrapper"):
        with st.container(key="teacher_topbar"):
            header_col, home_col = st.columns([1.8, 1], vertical_alignment="center")

            with header_col:
                header_dashboard()

            with home_col:
                if st.button("back to Home", type="secondary", key="loginbackbtn", shortcut="ctrl+backspace"):
                    st.session_state["login_type"] = None
                    st.rerun()

        if st.session_state["teacher_auth_mode"] == "login":
            st.markdown(
                '<h2 class="teacher-form-title">Login using password</h2>',
                unsafe_allow_html=True,
            )

            if st.session_state.get("teacher_login_notice"):
                st.toast(st.session_state.pop("teacher_login_notice"), icon=":material/check_circle:")

            username = st.text_input("Enter username", placeholder="@username", key="teacher_login_username")
            password = st.text_input(
                "Enter password",
                placeholder="Enter your password",
                type="password",
                key="teacher_login_password",
            )

            st.divider()
            with st.container(key="teacher_action_buttons"):
                login_col, register_col = st.columns(2)

                with login_col:
                    login_clicked = st.button(
                        "Login",
                        type="secondary",
                        icon=":material/person:",
                        key="teacher_login_btn",
                        shortcut="ctrl+enter",
                        use_container_width=True,
                    )

                with register_col:
                    if st.button(
                        "Register Instead",
                        type="primary",
                        icon=":material/person_add:",
                        key="teacher_show_register_btn",
                        use_container_width=True,
                    ):
                        st.session_state["teacher_auth_mode"] = "register"
                        st.rerun()

            if login_clicked:
                clean_username = username.strip()

                if not clean_username or not password:
                    st.toast("Please enter both username and password.", icon=":material/error:")
                else:
                    try:
                        if login_teacher(clean_username, password):
                            teacher_name = st.session_state.teacher_data.get("name", clean_username)
                            st.session_state["teacher_welcome_toast"] = f"Welcome back, {teacher_name}!"
                            st.rerun()
                        else:
                            st.toast("Invalid username or password.", icon=":material/error:")
                    except Exception as e:
                        st.toast(f"Could not log in right now: {e}", icon=":material/error:")
        else:
            st.markdown(
                '<h2 class="teacher-form-title">Register your teacher profile</h2>',
                unsafe_allow_html=True,
            )

            username = st.text_input("Enter username", placeholder="@username", key="teacher_reg_username")
            name = st.text_input("Enter name", placeholder="Full name", key="teacher_reg_name")
            password = st.text_input(
                "Enter password",
                placeholder="Enter your password",
                type="password",
                key="teacher_reg_password",
            )
            confirm_password = st.text_input(
                "Confirm password",
                placeholder="Confirm your password",
                type="password",
                key="teacher_reg_confirm_password",
            )

            st.divider()
            with st.container(key="teacher_action_buttons"):
                register_col, login_col = st.columns(2)

                with register_col:
                    register_clicked = st.button(
                        "Register Now",
                        type="primary",
                        icon=":material/person_add:",
                        key="teacher_register_btn",
                        use_container_width=True,
                    )

                with login_col:
                    if st.button(
                        "Login instead",
                        type="secondary",
                        icon=":material/person:",
                        key="teacher_show_login_btn",
                        use_container_width=True,
                    ):
                        st.session_state["teacher_auth_mode"] = "login"
                        st.rerun()

            if register_clicked:
                clean_username = username.strip()
                clean_name = name.strip()

                if not clean_username or not clean_name or not password or not confirm_password:
                    st.toast("Please fill in all fields.", icon=":material/error:")
                elif password != confirm_password:
                    st.toast("Passwords do not match.", icon=":material/error:")
                else:
                    try:
                        if check_teacher_exists(clean_username):
                            st.toast("Username already exists. Please choose another one.", icon=":material/error:")
                        else:
                            created = create_teacher(clean_username, password, clean_name)
                            if created:
                                st.session_state["teacher_auth_mode"] = "login"
                                st.session_state["teacher_login_notice"] = (
                                    "Teacher profile registered successfully! You can log in now."
                                )
                                st.rerun()
                            else:
                                st.toast("Registration failed. Please try again.", icon=":material/error:")
                    except Exception as e:
                        st.toast(f"Could not register right now: {e}", icon=":material/error:")

        footer_dashboard()
