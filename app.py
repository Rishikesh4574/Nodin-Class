import streamlit as st


def main():
    if 'login_type' not in st.session_state:
        st.session_state['login_type'] = None

    match st.session_state['login_type']:
        case 'teacher':
            from src.screens.teacher_screen import teacher_screen
            teacher_screen()

        case 'student':
            from src.screens.student_screen import student_screen
            student_screen()

        case None:
            from src.screens.home_screen import home_screen
            home_screen()


main()