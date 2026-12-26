from src.database.config import supabase_admin
import bcrypt


def hash_pass(pwd):
    return bcrypt.hashpw(
        pwd.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def check_pass(pwd, hashed):
    return bcrypt.checkpw(
        pwd.encode("utf-8"),
        hashed.encode("utf-8")
    )


def check_teacher_exists(username):

    response = (
        supabase_admin
        .table("teachers")
        .select("username")
        .eq("username", username)
        .limit(1)
        .execute()
    )

    return bool(response.data)


def create_teacher(username, password, name):

    data = {
        "username": username,
        "password": hash_pass(password),
        "name": name
    }

    response = (
        supabase_admin
        .table("teachers")
        .insert(data)
        .execute()
    )

    return response.data


def teacher_login(username, password):

    response = (
        supabase_admin
        .table("teachers")
        .select("*")
        .eq("username", username)
        .limit(1)
        .execute()
    )

    if response.data:

        teacher = response.data[0]

        if check_pass(password, teacher["password"]):
            teacher.pop("password", None)
            return teacher

    return None

def get_all_students():
    response = supabase_admin.table("students").select("*").execute()
    return response.data


def create_student(new_name, face_embedding=None, voice_embedding=None):
    data = {"name": new_name, "face_embedding": face_embedding, "voice_embedding": voice_embedding}
    response = supabase_admin.table("students").insert(data).execute()
    return response.data

def create_subject(subject_code, name, section, teacher_id):
    data = {"subject_code": subject_code, "name": name, "section": section, "teacher_id": teacher_id}
    response = supabase_admin.table("subjects").insert(data).execute()
    return response.data


def get_teacher_subject(teacher_id):
    response = (
        supabase_admin
        .table("subjects")
        .select("*, subject_students(count), attendence_logs(timestamp)")
        .eq("teacher_id", teacher_id)
        .execute()
    )

    subjects = response.data or []

    for sub in subjects:
        student_counts = sub.get("subject_students") or []
        sub["total_students"] = student_counts[0].get("count", 0) if student_counts else 0
        attendence = sub.get("attendence_logs") or []
        unique_session = len(set(log["timestamp"] for log in attendence if log.get("timestamp") is not None))
        sub["total_classes"] = unique_session

        sub.pop("subject_students", None)
        sub.pop("attendence_logs", None)

    return subjects

def enroll_student_to_subject(student_id, subject_id):
    data = {"student_id": student_id, "subject_id": subject_id}

    response = supabase_admin.table("subject_students").insert(data).execute()

    return response.data

def unenroll_student_to_subject(student_id, subject_id):
    response = supabase_admin.table("subject_students").delete().eq("student_id",student_id).eq("subject_id", subject_id).execute()

    return response.data

def get_student_subjects(student_id):
    response = supabase_admin.table("subject_students").select("*, subjects(*)").eq("student_id", student_id).execute()
    return response.data

def get_student_attendence(student_id):
    response = supabase_admin.table("attendence_logs").select("*, subjects(*)").eq("student_id", student_id).execute()
    return response.data


def create_attendence(logs):
    res = supabase_admin.table("attendence_logs").insert(logs).execute()
    return res.data

def get_attendence_for_teacher(teacher_id):
    response = (
        supabase_admin
        .table("attendence_logs")
        .select("*, subjects!inner(*)")
        .eq("subjects.teacher_id", teacher_id)
        .execute()
    )
    return response.data