import streamlit as st


def login_page(validate_login):

    # ─────────────────────────────────────
    # LOGIN PAGE CSS
    # ─────────────────────────────────────

    st.markdown("""
    <style>

    [data-testid="stAppViewContainer"] {
        background: linear-gradient(160deg,#0d9488 0%,#0f766e 30%,#065f5b 65%,#022c2c 100%);
        height:100vh;
        overflow:hidden;
    }

    [data-testid="stSidebar"] {
        display:none !important;
    }

    [data-testid="stAppViewBlockContainer"]{
        background:transparent !important;
        box-shadow:none !important;
        border-radius:0 !important;
        margin:0 !important;
        padding:0 !important;
        height:100vh !important;
        overflow:hidden !important;
    }

    .block-container{
        padding:0 !important;
        max-width:100% !important;
        height:100vh !important;
        display:flex !important;
        align-items:center !important;
        justify-content:center !important;
    }

    [data-testid="stForm"]{
        background:rgba(4,55,50,0.72) !important;
        backdrop-filter:blur(12px) !important;
        padding:42px 46px !important;
        border-radius:24px !important;
        border:1px solid rgba(255,255,255,0.09) !important;
        box-shadow:0 32px 90px rgba(0,0,0,0.5) !important;
        width:100%;
        max-width:500px;
    }

    input[type="text"],input[type="password"]{
        background:rgba(2,40,38,0.65) !important;
        border:1.5px solid rgba(255,255,255,0.1) !important;
        border-radius:12px !important;
        color:white !important;
        font-size:15px !important;
        height:52px !important;
    }

    input::placeholder{
        color:rgba(255,255,255,0.3) !important;
    }

    input:focus{
        border-color:rgba(245,158,11,0.55) !important;
        box-shadow:0 0 0 3px rgba(245,158,11,0.14) !important;
        outline:none !important;
    }

    [data-testid="stForm"] label{
        color:rgba(255,255,255,0.5) !important;
        font-size:11px !important;
        font-weight:600 !important;
        letter-spacing:0.9px !important;
        text-transform:uppercase !important;
    }

    [data-testid="stForm"] .stFormSubmitButton > button{
        width:100%;
        background:linear-gradient(90deg,#f59e0b,#fb923c) !important;
        color:white !important;
        border:none !important;
        border-radius:14px !important;
        height:54px !important;
        font-weight:700 !important;
        font-size:17px !important;
        box-shadow:0 8px 28px rgba(245,158,11,0.45) !important;
    }

    </style>
    """, unsafe_allow_html=True)

    # ─────────────────────────────────────
    # CENTER LAYOUT
    # ─────────────────────────────────────

    _, col, _ = st.columns([1,1.4,1])

    with col:

        st.markdown("""
        <div style="text-align:center;margin-bottom:30px">
            <h1 style="color:white;font-weight:800;font-size:56px;margin:0">
            Geno<span style="color:#f59e0b">Scan</span>
            </h1>
            <p style="color:rgba(255,255,255,0.5);font-size:15px;margin-top:10px">
            AI-Based SNP Analysis & Fetal Genetic Risk Prediction
            </p>
        </div>
        """, unsafe_allow_html=True)

        # ─────────────────────────────────
        # LOGIN FORM
        # ─────────────────────────────────

        with st.form("login_form"):

            researcher_id = st.text_input(
                "Researcher ID",
                placeholder="RES001 / RES002 / RES003"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="genomics123"
            )

            name = st.text_input(
                "Your Name",
                placeholder="Dr. Smith"
            )

            submitted = st.form_submit_button(
                "Sign In →",
                use_container_width=True
            )

            if submitted:

                user = validate_login(
                    researcher_id,
                    password,
                    name
                )

                if user:

                    st.session_state.logged_in = True
                    st.session_state.researcher_id = researcher_id
                    st.session_state.researcher_name = name

                    st.rerun()

                else:

                    st.error(
                        "Invalid credentials — check ID, name and password."
                    )

        st.markdown(
            "<p style='text-align:center;color:rgba(255,255,255,0.4);font-size:13px;margin-top:18px'>"
            "Demo: RES001 | Dr. Smith | genomics123"
            "</p>",
            unsafe_allow_html=True
        )