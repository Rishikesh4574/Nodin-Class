import streamlit as st
from supabase import create_client, Client

SUPABASE_URL = st.secrets["SUPABASE_URL"]

# Normal client
supabase: Client = create_client(
    supabase_url=SUPABASE_URL,
    supabase_key=st.secrets["SUPABASE_PUBLISHABLE_KEY"]
)

# Private server-side client
supabase_admin: Client = create_client(
    supabase_url=SUPABASE_URL,
    supabase_key=st.secrets["SUPABASE_SECRET_KEY"]
)