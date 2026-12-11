"""Account storage and Streamlit authentication screens."""

import hashlib
import hmac
import re
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path

import streamlit as st


AUTH_DB_PATH = Path(__file__).with_name("users.db")
PASSWORD_ITERATIONS = 600_000
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _initialize_database():
    """Create the local account table when it does not exist."""
    with closing(sqlite3.connect(AUTH_DB_PATH)) as connection:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    email TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    password_salt BLOB NOT NULL,
                    password_hash BLOB NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )


def _password_hash(password, salt):
    """Derive a slow hash so stored passwords cannot be read directly."""
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt, PASSWORD_ITERATIONS
    )


def register_user(name, email, password):
    """Validate and save one new account, returning its normalized email."""
    name = name.strip()
    email = email.strip().lower()
    if not name or len(name) > 80:
        raise ValueError("Enter your name (up to 80 characters).")
    if not EMAIL_PATTERN.fullmatch(email):
        raise ValueError("Enter a valid email address.")
    if len(password) < 8 or len(password) > 128:
        raise ValueError("Use a password between 8 and 128 characters.")

    salt = secrets.token_bytes(16)
    password_hash = _password_hash(password, salt)
    _initialize_database()
    try:
        with closing(sqlite3.connect(AUTH_DB_PATH)) as connection:
            with connection:
                connection.execute(
                    """
                    INSERT INTO users (email, name, password_salt, password_hash)
                    VALUES (?, ?, ?, ?)
                    """,
                    (email, name, salt, password_hash),
                )
    except sqlite3.IntegrityError as error:
        raise ValueError("An account with this email already exists.") from error
    return email


def authenticate_user(email, password):
    """Return the normalized email only when the saved password matches."""
    email = email.strip().lower()
    if not EMAIL_PATTERN.fullmatch(email) or not password or len(password) > 128:
        return None
    _initialize_database()
    with closing(sqlite3.connect(AUTH_DB_PATH)) as connection:
        row = connection.execute(
            "SELECT password_salt, password_hash FROM users WHERE email = ?",
            (email,),
        ).fetchone()
    if row is None:
        _password_hash(password, bytes(16))
        return None
    salt, expected_hash = row
    actual_hash = _password_hash(password, salt)
    return email if hmac.compare_digest(actual_hash, expected_hash) else None


def _apply_auth_styles():
    """Apply the shared green theme to the account screens."""
    st.markdown(
        """
        <style>
        :root {
            --bg:#F6FBF8; --panel:#E7F5EE; --border:#CFE3D8; --ink:#0F172A; --muted:#475569;
            --on-primary:#FFFFFF; --primary:#047857; --primary-hover:#065F46; --primary-soft:#D9F0E4;
            --accent:#F59E0B; --accent-soft:#FEF3C7; --accent-text:#B45309;
            --radius:14px; --radius-sm:10px;
            --shadow:0 1px 2px rgba(15,23,42,0.04),0 8px 24px rgba(15,23,42,0.06);
            --ring:0 0 0 3px rgba(4,120,87,0.28);
            --font-heading:'Plus Jakarta Sans',system-ui,sans-serif;
            --font-body:'Inter',system-ui,sans-serif;
        }
        html, body, [class*="st-"], button, input {
            font-family:var(--font-body);
        }
        [data-testid="stIconMaterial"], span[class*="material-symbols"], .material-symbols-rounded {
            font-family:"Material Symbols Rounded" !important;
        }
        [data-testid="stAppViewContainer"] {
            --text-color:var(--ink);
            --background-color:var(--bg);
            --secondary-background-color:var(--panel);
            color:var(--ink);
            background:var(--bg);
        }
        [data-testid="stMainBlockContainer"] {
            max-width: 1120px;
            padding-top: 2rem;
            padding-bottom: 0;
        }
        .block-container { padding-bottom:0 !important; }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stToolbar"], [data-testid="stStatusWidget"],
        [data-testid="stDecoration"], [data-testid="stAppDeployButton"] {
            display:none !important;
        }
        [data-testid="stMain"] h1,
        [data-testid="stMain"] h2,
        [data-testid="stMain"] label,
        [data-testid="stMain"] [data-testid="stWidgetLabel"] {
            color:var(--ink);
            font-family:var(--font-heading);
            font-weight:600;
        }
        [data-testid="stMain"] h1 { font-size:1.9rem; }
        [data-testid="stMain"] [data-testid="stCaptionContainer"] {
            color:var(--muted);
        }
        [data-testid="stForm"] {
            padding: 1.6rem;
            border:1px solid var(--border);
            border-radius:var(--radius);
            background:var(--on-primary);
            box-shadow:var(--shadow);
        }
        [data-testid="stForm"] [data-baseweb="input"] {
            color:var(--ink);
            background:var(--on-primary);
            border:1px solid var(--border);
        }
        [data-testid="stForm"] [data-baseweb="input"]:focus-within {
            border-color:var(--primary);
            box-shadow:var(--ring);
        }
        [data-testid="stForm"] [data-baseweb="input"] input {
            color:var(--ink);
            background:transparent;
        }
        [data-testid="stForm"] [data-baseweb="input"] button {
            display:flex;
            align-items:center;
            justify-content:center;
            min-width:40px;
            min-height:40px;
            padding:0 .6rem;
            color:var(--muted);
            background:transparent !important;
            border:0 !important;
            box-shadow:none !important;
        }
        [data-testid="stForm"] [data-baseweb="input"] button svg {
            display:block;
            width:18px;
            height:18px;
            color:var(--muted);
        }
        [data-testid="stForm"] button[kind="primary"],
        button[kind="primary"] {
            color:var(--on-primary);
            background:var(--primary);
            border-color:var(--primary);
        }
        [data-testid="stForm"] button[kind="primary"]:hover,
        button[kind="primary"]:hover {
            color:var(--on-primary);
            background:var(--primary-hover);
            border-color:var(--primary-hover);
        }
        [data-testid="stMain"] button:not([kind="primary"]) {
            color:var(--ink);
            background:var(--on-primary);
            border-color:var(--border);
        }
        .auth-brand {
            display: flex;
            align-items: center;
            gap: 10px;
            color:var(--ink);
            font-family:var(--font-heading);
            font-size: 1.15rem;
            font-weight: 600;
        }
        .logo-mark {
            width:36px;
            height:36px;
            border-radius:10px;
            background:var(--primary) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='20' height='20' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M7.9 20A9 9 0 1 0 4 16.1L2 22Z'/%3E%3C/svg%3E") center / 20px 20px no-repeat;
            flex:none;
        }
        .auth-panel {
            min-height: 390px;
            margin-top:1.5rem;
            padding: 2rem;
            border:1px solid var(--border);
            border-radius:var(--radius);
            background:var(--panel);
        }
        .auth-panel h2 { color:var(--ink); font-family:var(--font-heading); font-size:1.8rem; font-weight:600; }
        .auth-panel p, .auth-panel li { color:var(--muted); line-height:1.7; }
        .auth-panel ul { padding-left: 1.2rem; }
        @media (max-width: 700px) {
            [data-testid="stForm"] { padding: 1rem; }
            .auth-panel { min-height:auto; margin-top:1rem; padding:1.5rem; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _show_auth_intro(is_signup):
    """Show the account page's brand and matching feature panel."""
    title = "Create a stronger first impression." if is_signup else "Your next interview starts here."
    detail = (
        "Create your free account to begin personalized interview practice."
        if is_signup
        else "Sign in to continue practicing with questions tailored to your role and resume."
    )
    st.markdown(
        """
        <div class="auth-brand">
            <div class="logo-mark" aria-hidden="true" title="AI Interviewer"></div>
            AI Interviewer
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        f"""
        <div class="auth-panel">
            <h2>{title}</h2>
            <p>{detail}</p>
            <ul>
                <li>Practice with personalized interview questions</li>
                <li>Choose video or text interview mode</li>
                <li>Get focused feedback and a clear next step</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _start_demo():
    """Open the interview directly in guest demo mode."""
    st.query_params.clear()
    st.query_params["view"] = "interview"
    st.query_params["demo"] = "1"
    st.rerun()


def _open_view(view):
    """Navigate to the requested account screen."""
    st.query_params.clear()
    st.query_params["view"] = view
    st.rerun()


def _enter_interview(email):
    """Save the authenticated account in this browser session."""
    st.session_state.authenticated_email = email
    st.query_params.clear()
    st.query_params["view"] = "interview"
    st.rerun()


def render_login():
    """Render the login form and validate credentials against saved accounts."""
    _apply_auth_styles()
    left, right = st.columns([1, 1], gap="large")
    with left:
        _show_auth_intro(False)
    with right:
        st.title("Welcome back")
        st.caption("Sign in to your AI Interviewer account.")
        with st.form("login_form", enter_to_submit=False):
            email = st.text_input("Email address")
            password = st.text_input(
                "Password",
                type="password",
                help="Use the eye icon to show or hide your password.",
            )
            submitted = st.form_submit_button(
                "Log in", type="primary", use_container_width=True
            )
        if submitted:
            try:
                account_email = authenticate_user(email, password)
            except sqlite3.Error:
                st.error("Sign-in is temporarily unavailable. Please try again.")
            else:
                if account_email:
                    _enter_interview(account_email)
                st.error("The email or password is incorrect.")
        if st.button("Don't have an account? Sign up", use_container_width=True):
            _open_view("signup")
        if st.button("Try Demo", use_container_width=True):
            _start_demo()
        if st.button("Back to home", key="login_home"):
            st.query_params.clear()
            st.rerun()


def render_signup():
    """Render the account creation form and save a new account."""
    _apply_auth_styles()
    left, right = st.columns([1, 1], gap="large")
    with left:
        _show_auth_intro(True)
    with right:
        st.title("Create your account")
        st.caption("It only takes a moment to get started.")
        with st.form("signup_form"):
            name = st.text_input("Full name")
            email = st.text_input("Email address")
            password = st.text_input(
                "Password (8+ characters)", type="password"
            )
            confirmation = st.text_input(
                "Confirm password", type="password"
            )
            submitted = st.form_submit_button(
                "Create account", type="primary", use_container_width=True
            )
        if submitted:
            if password != confirmation:
                st.error("Your passwords do not match.")
            else:
                try:
                    account_email = register_user(name, email, password)
                except ValueError as error:
                    st.error(str(error))
                except sqlite3.Error:
                    st.error("Account creation is temporarily unavailable. Please try again.")
                else:
                    _enter_interview(account_email)
        if st.button("Already have an account? Log in", use_container_width=True):
            _open_view("login")
        if st.button("Try Demo", use_container_width=True):
            _start_demo()
        if st.button("Back to home", key="signup_home"):
            st.query_params.clear()
            st.rerun()
