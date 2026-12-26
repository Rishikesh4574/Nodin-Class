import streamlit as st 
from src.pipelines.voice_pipeline import process_bulk_audio
from src.database.config import supabase_admin
from datetime import datetime
import pandas as pd
from src.components.dialog_attendence_results import show_attendence_results

@st.dialog("Voice Attendence")
def voice_attendence_dialog(selected_subject_id):

    st.write("Record audio of students saying i am present. Then AI will recognize the students")

    audio_data = st.audio_input("Record classroom audio")

    if st.button("Analyze Audio", width="stretch", type="primary"):
        if not audio_data:
            st.warning("Please record classroom audio first.")
            return

        with st.spinner("Processing Audio data"):
            enrolled_res = supabase_admin.table("subject_students").select("*, students(*)").eq("subject_id", selected_subject_id).execute()
            enrolled_students = enrolled_res.data

            if not enrolled_students:
                st.warning("No students enrolled in this course")
                return
            candidate_dict = {
                s["students"]["student_id"]: s["students"]["voice_embedding"]
                for s in enrolled_students if s.get("students") and s["students"].get("voice_embedding")
            }

            if not candidate_dict:
                st.error("No enrolled students have voice profiles registered")
                return

            auto_bytes = audio_data.read()

            detected_score = process_bulk_audio(auto_bytes, candidate_dict)

            results, attendence_to_log = [], []

            current_timestamp = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

            for node in enrolled_students:
                student = node["students"]
                scores = detected_score.get(student["student_id"], 0.0)
                is_present = scores > 0

                results.append({
                    "Name": student["name"],
                    "ID": student["student_id"],
                    "Sources": f"Voice ({scores:.2f})" if is_present else "-",
                    "Status": "✅ Present" if is_present else "❌ Absent"
                })

                attendence_to_log.append({
                    "student_id": student["student_id"],
                    "subject_id": selected_subject_id,
                    "timestamp": current_timestamp,
                    "is_present": bool(is_present)
                })
            st.session_state.voice_attendence_results = (pd.DataFrame(results), attendence_to_log)


    if st.session_state.get("voice_attendence_results"):
        st.divider()
        df_results, logs = st.session_state.voice_attendence_results
        show_attendence_results(df_results, logs)