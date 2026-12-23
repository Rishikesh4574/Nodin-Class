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