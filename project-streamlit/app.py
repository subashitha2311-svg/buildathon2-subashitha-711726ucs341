"""
My Buildathon 2 project (Streamlit)
Password Strength Checker: change this line to your project name

Run (terminal inside the project-streamlit folder):
    streamlit run app.py

This boilerplate already works: you type something, click Add, and it shows a list.
Keep the 7-part structure, and replace the example parts with YOUR idea.
"""
import streamlit as st

# ---------- 1. Page setup ----------
# password strength checker: your app's name and an emoji
st.set_page_config(page_title="Password Strength Checker", page_icon="🚀")


# ---------- 2. Memory (session_state) ----------
# Everything your app must REMEMBER between clicks goes here.
# (Remember: every click reruns this whole file from the top.)
# Password Strength Checker: add what your app needs, e.g. st.session_state.score = 0
if "entries" not in st.session_state:
    st.session_state.entries = []


# ---------- 3. Sidebar (optional) ----------
with st.sidebar:
    st.header("About")
    st.write("Password Strength Checker: create a strong password, and subashitha")


# ---------- 4. Title ----------
st.title("Password Strength Checker")
st.caption("🚀 Password Strength Checker:Check if your password weak or strong!")


# ---------- 5. Inputs ----------
# Password Strength Checker: replace with your inputs (text_input, number_input, selectbox, slider...)
password = st.text_input("Enter a password",type="password")



# ---------- 6. Action + logic ----------
# Password Strength Checker: replace with what should happen when the user clicks
if st.button("check strength"):
    if password:
        score = 0
    if len(password) >= 8:
        score += 1
    if any(ch.isupper() for ch in password):
        score += 1
    if any(ch.islower() for ch in password):
        score += 1
    if any(ch.isdigit() for ch in password):
        score += 1
        st.write("Score:", score)

    else:
        st.warning("Please type something first.")


# ---------- 7. Output ----------
# TODO: show your results: st.write, st.metric, st.table, st.bar_chart...
st.subheader("Your items")
if st.session_state.entries:
    for number, item in enumerate(st.session_state.entries, start=1):
        st.write(f"{number}. {item}")
else:
    st.info("Nothing yet. Add something above!")
