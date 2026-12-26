import html
import numpy as np
from datetime import datetime
import streamlit as st
import pandas as pd
from src.components.footer import footer_dashboard
from src.components.header import header_dashboard
from src.database.db import (
    check_teacher_exists,
    create_teacher,
    teacher_login,
    get_teacher_subject,
    get_attendence_for_teacher
)
from src.pipelines.face_pipeline import predict_attendence
from src.database.config import supabase_admin
from src.ui.style_base_layout import (
    style_background_dashboard,
    style_base_layout,
    style_teacher_registration,
)

from src.components.dialog_create_subject import create_subject_dialog
from src.components.dialog_share_subject import share_subject_dialog
from src.components.dialog_add_photo import add_photos_dialog
from src.components.dialog_attendence_results import attendence_result_dialog
from src.components.dialog_voice_attendence import voice_attendence_dialog
from src.components.subject_card import subject_card

def teacher_dashboard():
    style_background_dashboard()
    style_base_layout()
    style_teacher_registration()

    if st.session_state.get("teacher_welcome_toast"):
        st.toast(st.session_state.pop("teacher_welcome_toast"), icon=":material/check_circle:")

    teacher_data = st.session_state.teacher_data
    teacher_name = html.escape(str(teacher_data.get("name", teacher_data.get("username", ""))))

    with st.container(key="teacher_dashboard_wrapper"):
        with st.container(key="teacher_dashboard_topbar"):
            c1, c2 = st.columns([1.15, 1], vertical_alignment="center")

            with c1:
                header_dashboard()

            with c2:
                st.markdown(
                    f'<h2 class="teacher-dashboard-welcome">Welcome, {teacher_name}</h2>',
                    unsafe_allow_html=True,
                )
                if st.button("Logout", type="secondary", key="loginbackbtn", shortcut="ctrl+backspace"):
                    st.session_state["is_logged_in"] = False
                    del st.session_state.teacher_data
                    st.rerun()

        if "current_teacher_tab" not in st.session_state:
            st.session_state.current_teacher_tab = "take_attendence"

        tab1, tab2, tab3 = st.columns(3)

        with tab1:
            type1 = "primary" if st.session_state.current_teacher_tab == "take_attendence" else "tertiary"
            if st.button("Take Attendance", type=type1, width="stretch", icon=":material/ar_on_you:"):
                st.session_state.current_teacher_tab = "take_attendence"
                st.rerun()

        with tab2:
            type2 = "primary" if st.session_state.current_teacher_tab == "manage_subjects" else "tertiary"
            if st.button("Manage Subjects", type=type2, width="stretch", icon=":material/book_ribbon:"):
                st.session_state.current_teacher_tab = "manage_subjects"
                st.rerun()

        with tab3:
            type3 = "primary" if st.session_state.current_teacher_tab == "attendence_records" else "tertiary"
            if st.button("Attendance Records", type=type3, width="stretch", icon=":material/cards_stack:"):
                st.session_state.current_teacher_tab = "attendence_records"
                st.rerun()

        st.divider()

        if st.session_state.current_teacher_tab == "take_attendence":
            teacher_tab_take_attendence()
        elif st.session_state.current_teacher_tab == "manage_subjects":
            teacher_tab_manage_subjects()
        elif st.session_state.current_teacher_tab == "attendence_records":
            teacher_tab_attendence_records()

        footer_dashboard()

def teacher_tab_take_attendence():
    teacher_id = st.session_state.teacher_data["teacher_id"]
    st.markdown('<h2 class="teacher-section-title">Take AI Attendance</h2>', unsafe_allow_html=True)

    if "attendence_images" not in st.session_state:
        st.session_state.attendence_images = []

    subjects = get_teacher_subject(teacher_id=teacher_id)

    if not subjects:
        st.warning("You haven't created a subject yet! Please create one to begin!")
        return

    subject_options = {f"{s['name']} - {s['subject_code']}": s["subject_id"] for s in subjects}

    col1, col2 = st.columns([3, 1], vertical_alignment="bottom")

    with col1:
        selected_subject_label = st.selectbox("Select Subject", options=list(subject_options.keys()))

    with col2:
        if st.button("Add Photos", type="primary", icon=":material/photo_prints:", width="stretch"):
            add_photos_dialog()

    selected_subject_id = subject_options[selected_subject_label]

    st.divider()

    if st.session_state.attendence_images:
        st.markdown('<h2 class="teacher-section-title">Added Photos</h2>', unsafe_allow_html=True)
        galary_cols = st.columns(4)

        for idx, img in enumerate(st.session_state.attendence_images):
            with galary_cols[idx % 4]:
                st.image(img, width="stretch", caption=f"Photo {idx + 1}")

    c1, c2, c3 = st.columns(3)

    has_photos = bool(st.session_state.attendence_images)
    with c1:
        if st.button("Clear all photos", width="stretch", type="tertiary", icon=":material/delete:", disabled=not has_photos):
            st.session_state.attendence_images = []
            st.rerun()

    with c2:
        if st.button("Run Face Analysis", width="stretch", type="secondary", icon=":material/analytics:", disabled=not has_photos):
            with st.spinner("Deep scanning classroom photos..."):
                all_detected_id = {}

                for idx, img in enumerate(st.session_state.attendence_images):
                    img_np = np.array(img.convert("RGB"))
                    detected, _, _ = predict_attendence(img_np)

                    if detected:
                        for sid in detected.keys():
                            student_id = int(sid)
                            all_detected_id.setdefault(student_id, []).append(f"Photo {idx + 1}")

                enrolled_res = supabase_admin.table("subject_students").select("*, students(*)").eq("subject_id", selected_subject_id).execute()
                enrolled_students = enrolled_res.data

                if not enrolled_students:
                    st.warning("No students enrolled in this course")
                else:
                    results, attendence_to_log = [], []

                    current_timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

                    for node in enrolled_students:
                        student = node["students"]
                        sources = all_detected_id.get(int(student["student_id"]), [])
                        is_present = len(sources) > 0

                        results.append({
                            "Name": student["name"],
                            "ID": student["student_id"],
                            "Source": ", ".join(sources) if is_present else "-",
                            "Status": "✅ Present" if is_present else "❌ Absent"
                        })

                        attendence_to_log.append({
                            "student_id": student["student_id"],
                            "subject_id": selected_subject_id,
                            "timestamp": current_timestamp,
                            "is_present": bool(is_present)
                        })

                    attendence_result_dialog(pd.DataFrame(results), attendence_to_log)

    with c3:
        if st.button("Use Voice Attendance", type="primary", width="stretch", icon=":material/mic:"):
            voice_attendence_dialog(selected_subject_id)






def teacher_tab_manage_subjects():
    teacher_id = st.session_state.teacher_data["teacher_id"]
    col1, col2 = st.columns([1, 1], vertical_alignment="center")
    with col1:
        st.markdown('<h2 class="teacher-section-title">Manage<br/>Subjects</h2>', unsafe_allow_html=True)
    with col2:
        if st.button("Create New Subject", type="secondary", width="stretch"):
            create_subject_dialog(teacher_id)


    # list all subjects
    subjects = get_teacher_subject(teacher_id)
    if subjects:
        for sub in subjects:
            stats = [
                ("👥", "Students", sub["total_students"]),
                ("🕰️", "Classes", sub["total_classes"])
            ]
            sub_name = sub.get("name") or sub.get("subject_name", "")
            sub_code = sub.get("subject_code") or sub.get("subject_id", "")

            def share_btn(s_name=sub_name, s_code=sub_code):
                if st.button(f"Share Code: {s_name}", key=f"Share_{s_code}", type="secondary", icon=":material/share:"):
                    share_subject_dialog(s_name, s_code)
                st.space()

            subject_card(
                name=sub_name,
                code=sub_code,
                section=sub.get("section", ""),
                stats=stats,
                footer_callback=share_btn
            )
    else:
        st.info("NO SUBJECTS FOUND. CREATE ONE ABOVE")

def teacher_tab_attendence_records():
    st.markdown('<h2 class="teacher-section-title">Attendance Records</h2>', unsafe_allow_html=True)

    teacher_id = st.session_state.teacher_data["teacher_id"]

    records = get_attendence_for_teacher(teacher_id)

    if not records:
        st.info("No attendance records found yet.")
        return

    data = []

    for r in records:
        ts = r.get("timestamp")

        data.append({
            "ts_group": ts.split(".")[0] if ts else None,
            "Time": datetime.fromisoformat(ts).strftime("%Y-%m-%d %I:%M %p") if ts else "N/A",
            "Subject": r["subjects"]["name"],
            "Subject Code": r["subjects"]["subject_code"],
            "is_present": bool(r.get("is_present", False)),
        })

    df = pd.DataFrame(data)

    summary = (
        df.groupby(["ts_group", "Time", "Subject", "Subject Code"])
        .agg(
            present_count=("is_present", "sum"),
            total_count=("is_present", "count")
        ).reset_index()
    )

    summary["Attendance Stats"] = (
        "✅ " + summary["present_count"].astype(str) + " / " + summary["total_count"].astype(str) + " Students"
    )

    display_df = (
        summary.sort_values(by="ts_group", ascending=False)
        [["Time", "Subject", "Subject Code", "Attendance Stats"]]
    )

    st.dataframe(display_df, width="stretch", hide_index=True)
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
