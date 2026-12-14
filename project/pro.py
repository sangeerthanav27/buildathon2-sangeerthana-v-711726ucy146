import math
import secrets
import string

import streamlit as st

COMMON = {"password", "123456", "12345678", "qwerty", "admin", "welcome",
          "iloveyou", "abc123", "password123", "letmein"}


def analyse(pw):
    """Return (score 0-100, entropy in bits, list of tips)."""
    checks = [
        (len(pw) >= 12, "Use at least 12 characters."),
        (any(c.islower() for c in pw), "Add a lowercase letter."),
        (any(c.isupper() for c in pw), "Add an uppercase letter."),
        (any(c.isdigit() for c in pw), "Add a number."),
        (any(c in string.punctuation for c in pw), "Add a symbol."),
    ]
    tips = [tip for passed, tip in checks if not passed]

    # Size of the character pool the password draws from
    pool = 0
    for chars in (string.ascii_lowercase, string.ascii_uppercase,
                  string.digits, string.punctuation):
        if any(c in chars for c in pw):
            pool += len(chars)
    entropy = len(pw) * math.log2(pool) if pool else 0

    score = min(100, int(entropy))
    if pw.lower() in COMMON:
        score = 5
        tips.insert(0, "This is a very common password. Change it.")
    return score, entropy, tips


def generate(length):
    groups = [string.ascii_lowercase, string.ascii_uppercase,
              string.digits, string.punctuation]
    chars = [secrets.choice(g) for g in groups]
    chars += [secrets.choice("".join(groups)) for _ in range(length - 4)]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)
    st.set_page_config(page_title="Password Strength Checker", page_icon="🔐")
st.title("🔐 Password Strength Checker")

check_tab, make_tab = st.tabs(["Check a password", "Generate a password"])

with check_tab:
    pw = st.text_input("Enter a sample password", type="password")
    if pw:
        score, entropy, tips = analyse(pw)
        if score < 40:
            st.error("Weak password")
        elif score < 70:
            st.warning("Medium password")
        else:
            st.success("Strong password")
        st.progress(score / 100)

        col1, col2 = st.columns(2)
        col1.metric("Length", len(pw))
        col2.metric("Estimated entropy", f"{entropy:.0f} bits")

        for tip in tips:
            st.write("•", tip)

with make_tab:
    length = st.slider("Password length", 8, 32, 16)
    if st.button("Generate password"):
        st.code(generate(length), language=None)