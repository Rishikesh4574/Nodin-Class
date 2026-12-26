# Nodin Class

A classroom attendance web app built with Streamlit and Supabase. Teachers can take attendance from classroom photos or voice recordings, and students can log in with their face, enroll in subjects, and check their attendance counts.

## Features

### Teacher Portal
- Register and log in with username and password (hashed with `bcrypt`).
- Create and manage subjects (subject name, code, and section).
- Share a subject join code, link, or QR code with students.
- Take attendance from uploaded or camera-captured classroom photos using face recognition.
- Take attendance from classroom audio using voice recognition.
- Review detected students in a confirmation dialog before saving attendance.
- View attendance records grouped by class session.

### Student Portal
- Log in using FaceID via webcam.
- Register a new student profile with a face photo and optional voice sample.
- Enroll in subjects using a subject code or a `?join-code=` link.
- Unenroll from subjects and view total vs. attended class counts per subject.

## Tech Stack

- **Frontend / App:** Streamlit
- **Database:** Supabase (PostgreSQL)
- **Face Recognition:** `dlib-bin`, `face_recognition_models`, `scikit-learn` (linear SVM + Euclidean distance check)
- **Voice Recognition:** `resemblyzer`, `librosa`, `torch`
- **Other:** `pandas`, `numpy`, `Pillow`, `bcrypt`, `segno` (QR codes)

## Project Structure

```text
AI_intelligent_attendence/
├── app.py
├── requirements.txt
├── .streamlit/
│   └── secrets.toml
└── src/
    ├── components/
    │   ├── dialog_add_photo.py
    │   ├── dialog_attendence_results.py
    │   ├── dialog_auto_enroll.py
    │   ├── dialog_create_subject.py
    │   ├── dialog_enroll.py
    │   ├── dialog_share_subject.py
    │   ├── dialog_voice_attendence.py
    │   ├── footer.py
    │   ├── header.py
    │   └── subject_card.py
    ├── database/
    │   ├── config.py
    │   └── db.py
    ├── pipelines/
    │   ├── face_pipeline.py
    │   └── voice_pipeline.py
    ├── screens/
    │   ├── home_screen.py
    │   ├── student_screen.py
    │   └── teacher_screen.py
    └── ui/
        └── style_base_layout.py
```

## Database Tables (Supabase)

The app expects these tables in the `public` schema:

- `teachers` (`teacher_id`, `username`, `password`, `name`)
- `students` (`student_id`, `name`, `face_embedding`, `voice_embedding`)
- `subjects` (`subject_id`, `subject_code`, `name`, `section`, `teacher_id`)
- `subject_students` (`student_id`, `subject_id`)
- `attendence_logs` (`student_id`, `subject_id`, `timestamp`, `is_present`)

Make sure the `service_role` has access to all five tables if you are using custom grants/RLS.

## Setup and Running Locally

1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd AI_intelligent_attendence
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   # macOS / Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Add your Supabase credentials in `.streamlit/secrets.toml`:
   ```toml
   SUPABASE_URL = "https://your-project.supabase.co"
   SUPABASE_PUBLISHABLE_KEY = "your-publishable-or-anon-key"
   SUPABASE_SECRET_KEY = "your-service-role-key"
   ```

5. Run the app:
   ```bash
   streamlit run app.py
   ```

The app opens at `http://localhost:8501`.

## Notes

- Keep `.streamlit/secrets.toml` out of version control.
- Face recognition stores 128-value embeddings and voice recognition stores 256-value embeddings.
- On PyTorch 2.6+, `resemblyzer`'s checkpoint needs `weights_only=False`; this is handled in `src/pipelines/voice_pipeline.py`.
- The QR share link currently defaults to `http://localhost:8501` in `src/components/dialog_share_subject.py`. Change `app_domain` there if you deploy it elsewhere.

## Author

Created by Rishikesh Karale
