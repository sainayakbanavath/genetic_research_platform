# import streamlit as st
# import sqlite3
# import hashlib
# import os
# import pandas as pd
# import numpy as np

# # ─────────────────────────────────────────
# # PAGE CONFIG
# # ─────────────────────────────────────────

# st.set_page_config(
#     page_title="GenoScan – Genetic Research Platform",
#     layout="wide",
#     initial_sidebar_state="expanded"
# )

# # ─────────────────────────────────────────
# # DATABASE SETUP
# # ─────────────────────────────────────────

# DB_PATH = "database/db.sqlite"


# def hash_password(password):
#     return hashlib.sha256(password.encode()).hexdigest()


# def setup_database():
#     os.makedirs("database", exist_ok=True)
#     conn = sqlite3.connect(DB_PATH)
#     cursor = conn.cursor()

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS researchers (
#         id            TEXT PRIMARY KEY,
#         name          TEXT,
#         password_hash TEXT
#     )""")

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS patients (
#         id         INTEGER PRIMARY KEY AUTOINCREMENT,
#         patient_id TEXT,
#         name       TEXT,
#         age        INTEGER,
#         gender     TEXT,
#         created_at TEXT
#     )""")

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS predictions (
#         id         INTEGER PRIMARY KEY AUTOINCREMENT,
#         patient_id TEXT,
#         model      TEXT,
#         result     TEXT,
#         created_at TEXT
#     )""")

#     researchers = [
#         ("RES001", "Dr. Smith",   hash_password("genomics123")),
#         ("RES002", "Dr. Patel",   hash_password("genomics123")),
#         ("RES003", "Dr. Johnson", hash_password("genomics123")),
#     ]
#     cursor.executemany(
#         "INSERT OR IGNORE INTO researchers (id, name, password_hash) VALUES (?,?,?)",
#         researchers
#     )
#     conn.commit()
#     conn.close()


# setup_database()


# def get_connection():
#     return sqlite3.connect(DB_PATH)


# def validate_login(user_id, password, name):
#     conn = get_connection()
#     cursor = conn.cursor()
#     hashed = hash_password(password)
#     cursor.execute(
#         "SELECT * FROM researchers WHERE id=? AND name=? AND password_hash=?",
#         (user_id, name, hashed)
#     )
#     result = cursor.fetchone()
#     conn.close()
#     return result


# # ─────────────────────────────────────────
# # SESSION STATE
# # ─────────────────────────────────────────

# for key, default in [
#     ("logged_in", False),
#     ("researcher_id", ""),
#     ("researcher_name", ""),
#     ("page", "Dashboard"),
# ]:
#     if key not in st.session_state:
#         st.session_state[key] = default


# # ─────────────────────────────────────────
# # GLOBAL CSS
# # ─────────────────────────────────────────

# st.markdown("""
# <style>

# @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
# *, *::before, *::after { font-family: 'Inter', sans-serif !important; box-sizing: border-box; }

# /* Hide Streamlit chrome */
# header[data-testid="stHeader"],
# footer, #MainMenu,
# [data-testid="collapsedControl"],
# [data-testid="stSidebarCollapseButton"],
# button[kind="header"] { display: none !important; }

# /* App background */
# [data-testid="stAppViewContainer"] { background: #eef2f2 !important; }

# /* ══════════════════════════════════════
#    SIDEBAR — teal, starts from very top
# ══════════════════════════════════════ */
# [data-testid="stSidebar"] {
#     background: linear-gradient(180deg, #008080 0%, #006868 50%, #004c4c 100%) !important;
#     min-width: 252px !important;
#     max-width: 252px !important;
# }
# [data-testid="stSidebar"] > div:first-child,
# [data-testid="stSidebar"] > div:first-child > div:first-child,
# [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
#     padding-top: 0 !important;
#     margin-top:  0 !important;
#     gap: 0 !important;
# }
# [data-testid="stSidebar"] * { color: white !important; }

# .sb-brand {
#     display: block;
#     padding: 20px 18px 16px 18px;
#     font-size: 22px;
#     font-weight: 800;
#     color: white !important;
#     background: rgba(0,0,0,0.15);
#     border-bottom: 1px solid rgba(255,255,255,0.12);
#     margin: 0;
#     line-height: 1.2;
# }
# .sb-brand small {
#     display: block;
#     font-size: 10px;
#     font-weight: 400;
#     letter-spacing: 1px;
#     text-transform: uppercase;
#     color: rgba(255,255,255,0.45) !important;
#     margin-top: 3px;
# }
# .sb-brand span { color: #f59e0b; }

# .sb-badge {
#     background: rgba(255,255,255,0.1);
#     border-radius: 10px;
#     padding: 10px 14px;
#     margin: 14px 12px 4px 12px;
#     font-size: 11px;
#     color: rgba(255,255,255,0.55) !important;
#     line-height: 1.8;
# }
# .sb-badge strong {
#     display: block;
#     color: white !important;
#     font-size: 14px;
#     font-weight: 600;
# }

# .sb-divider {
#     border: none;
#     border-top: 1px solid rgba(255,255,255,0.13);
#     margin: 10px 0 4px 0;
# }

# .sb-nav-label {
#     display: block;
#     font-size: 10px;
#     font-weight: 600;
#     letter-spacing: 1.3px;
#     text-transform: uppercase;
#     color: rgba(255,255,255,0.38) !important;
#     padding: 10px 18px 4px 18px;
# }

# [data-testid="stSidebar"] .stButton > button {
#     background: transparent !important;
#     color: rgba(255,255,255,0.80) !important;
#     border: none !important;
#     border-left: 3px solid transparent !important;
#     border-radius: 0 !important;
#     text-align: left !important;
#     justify-content: flex-start !important;
#     padding: 11px 20px !important;
#     font-size: 13.5px !important;
#     font-weight: 500 !important;
#     width: 100% !important;
#     transition: all 0.15s ease !important;
#     box-shadow: none !important;
#     margin: 0 !important;
# }
# [data-testid="stSidebar"] .stButton > button:hover {
#     background: rgba(245,158,11,0.18) !important;
#     color: #fbbf24 !important;
#     border-left: 3px solid #f59e0b !important;
#     padding-left: 24px !important;
# }

# /* ══════════════════════════════════════
#    MAIN CONTENT — white card
# ══════════════════════════════════════ */
# .block-container { padding: 0 !important; max-width: 100% !important; }

# [data-testid="stAppViewBlockContainer"] {
#     background: white !important;
#     border-radius: 20px !important;
#     padding: 36px 42px !important;
#     margin: 16px 16px 16px 0 !important;
#     box-shadow: 0 2px 18px rgba(0,0,0,0.07) !important;
#     height: calc(100vh - 32px) !important;
#     overflow-y: auto !important;
#     overflow-x: hidden !important;
# }

# h1, h2, h3 { color: #007a7a !important; font-weight: 700 !important; }
# p { color: #374151 !important; }

# [data-testid="metric-container"] {
#     background: white !important;
#     border-radius: 14px !important;
#     padding: 20px 24px !important;
#     box-shadow: 0 2px 14px rgba(0,0,0,0.08) !important;
#     border-left: 4px solid #f59e0b !important;
# }
# [data-testid="metric-container"] label {
#     color: #6b7280 !important;
#     font-size: 11px !important;
#     font-weight: 600 !important;
#     text-transform: uppercase !important;
#     letter-spacing: 0.6px !important;
# }
# [data-testid="metric-container"] [data-testid="stMetricValue"] {
#     color: #111827 !important;
#     font-size: 34px !important;
#     font-weight: 700 !important;
# }

# .welcome-banner {
#     background: linear-gradient(135deg, #0f766e 0%, #0891b2 100%);
#     padding: 28px 32px;
#     border-radius: 16px;
#     margin-bottom: 28px;
#     box-shadow: 0 4px 18px rgba(8,145,178,0.18);
# }
# .welcome-banner h2 {
#     color: white !important; font-size: 22px !important;
#     font-weight: 700 !important; margin: 0 0 6px 0 !important;
# }
# .welcome-banner p { color: rgba(255,255,255,0.82) !important; font-size: 14px !important; margin: 0 !important; }

# [data-testid="stInfo"]    { background:#f0faf9 !important; border-left:4px solid #008080 !important; border-radius:12px !important; }
# [data-testid="stSuccess"] { background:#f0fdf4 !important; border-left:4px solid #22c55e !important; border-radius:10px !important; }
# [data-testid="stError"]   { background:#fef2f2 !important; border-left:4px solid #ef4444 !important; border-radius:10px !important; }

# .section-card {
#     background: #f9fafb; border-radius: 14px;
#     padding: 22px 26px; border: 1px solid #e5e7eb; margin-top: 8px;
# }
# .section-card p { color: #374151 !important; font-size: 14px !important; margin-bottom: 8px !important; line-height: 1.6 !important; }

# [data-testid="stAppViewBlockContainer"] .stButton > button {
#     background: linear-gradient(90deg,#f59e0b,#fb923c) !important;
#     color: white !important; border: none !important;
#     border-radius: 10px !important; font-weight: 600 !important;
#     box-shadow: 0 2px 8px rgba(245,158,11,0.3) !important;
# }

# </style>
# """, unsafe_allow_html=True)


# # ─────────────────────────────────────────
# # LOGIN PAGE
# # ─────────────────────────────────────────

# if not st.session_state.logged_in:

#     st.markdown("""
#     <style>

#     /* Full-screen teal gradient */
#     [data-testid="stAppViewContainer"] {
#         background: linear-gradient(160deg, #0d9488 0%, #0f766e 30%, #065f5b 65%, #022c2c 100%) !important;
#         height: 100vh !important;
#         overflow: hidden !important;
#     }

#     /* Hide sidebar */
#     [data-testid="stSidebar"] { display: none !important; }

#     /* Transparent main block */
#     [data-testid="stAppViewBlockContainer"] {
#         background: transparent !important;
#         box-shadow: none !important;
#         border-radius: 0 !important;
#         margin: 0 !important;
#         padding: 0 !important;
#         height: 100vh !important;
#         overflow: hidden !important;
#     }
#     .block-container {
#         padding: 0 !important;
#         max-width: 100% !important;
#         height: 100vh !important;
#         display: flex !important;
#         align-items: center !important;
#         justify-content: center !important;
#     }

#     /* Login card */
#     [data-testid="stForm"] {
#         background: rgba(4, 55, 50, 0.72) !important;
#         backdrop-filter: blur(12px) !important;
#         -webkit-backdrop-filter: blur(12px) !important;
#         padding: 42px 46px !important;
#         border-radius: 24px !important;
#         border: 1px solid rgba(255,255,255,0.09) !important;
#         box-shadow: 0 32px 90px rgba(0,0,0,0.5) !important;
#         width: 100% !important;
#         max-width: 500px !important;
#     }

#     /* Input fields */
#     input[type="text"], input[type="password"] {
#         background: rgba(2,40,38,0.65) !important;
#         border: 1.5px solid rgba(255,255,255,0.1) !important;
#         border-radius: 12px !important;
#         color: white !important;
#         font-size: 15px !important;
#         height: 52px !important;
#     }
#     input::placeholder { color: rgba(255,255,255,0.28) !important; }
#     input:focus {
#         border-color: rgba(245,158,11,0.55) !important;
#         box-shadow: 0 0 0 3px rgba(245,158,11,0.14) !important;
#         outline: none !important;
#     }

#     /* Labels */
#     [data-testid="stForm"] label,
#     [data-testid="stForm"] [data-testid="InputInstructions"] {
#         color: rgba(255,255,255,0.5) !important;
#         font-size: 11px !important;
#         font-weight: 600 !important;
#         letter-spacing: 0.9px !important;
#         text-transform: uppercase !important;
#     }

#     /* Sign In button */
#     [data-testid="stForm"] .stFormSubmitButton > button {
#         width: 100% !important;
#         background: linear-gradient(90deg, #f59e0b 0%, #fb923c 100%) !important;
#         color: white !important;
#         border: none !important;
#         border-radius: 14px !important;
#         padding: 0 !important;
#         height: 54px !important;
#         font-weight: 700 !important;
#         font-size: 17px !important;
#         letter-spacing: 0.2px !important;
#         margin-top: 6px !important;
#         box-shadow: 0 8px 28px rgba(245,158,11,0.45) !important;
#         transition: all 0.2s ease !important;
#     }
#     [data-testid="stForm"] .stFormSubmitButton > button:hover {
#         background: linear-gradient(90deg, #fbbf24 0%, #f97316 100%) !important;
#         transform: translateY(-1px) !important;
#         box-shadow: 0 10px 32px rgba(245,158,11,0.6) !important;
#     }

#     /* Spacing inside form */
#     [data-testid="stForm"] [data-testid="stVerticalBlock"] { gap: 14px !important; }

#     </style>
#     """, unsafe_allow_html=True)

#     # Centered 3-column layout
#     _, col, _ = st.columns([1, 1.5, 1])

#     with col:

#         # GenoScan heading
#         st.markdown("""
#         <div style="text-align:center; margin-bottom:30px; padding-top:0;">
#             <h1 style="
#                 color: white;
#                 font-weight: 800;
#                 font-size: 56px;
#                 letter-spacing: -1.5px;
#                 margin: 0;
#                 line-height: 1.05;
#             ">Geno<span style="color:#f59e0b">Scan</span></h1>
#             <p style="
#                 color: rgba(255,255,255,0.5);
#                 font-size: 15px;
#                 margin-top: 10px;
#                 letter-spacing: 0.1px;
#             ">AI-Based SNP Analysis &amp; Fetal Genetic Risk Prediction</p>
#         </div>
#         """, unsafe_allow_html=True)

#         # Login form
#         with st.form("login_form"):

#             researcher_id = st.text_input(
#                 "Researcher ID",
#                 placeholder="RES001 / RES002 / RES003"
#             )

#             password = st.text_input(
#                 "Password",
#                 type="password",
#                 placeholder="genomics123"
#             )

#             name = st.text_input(
#                 "Your Name",
#                 placeholder="Dr. Smith"
#             )

#             submitted = st.form_submit_button("Sign In →", use_container_width=True)

#             if submitted:
#                 if validate_login(researcher_id, password, name):
#                     st.session_state.logged_in = True
#                     st.session_state.researcher_id = researcher_id
#                     st.session_state.researcher_name = name
#                     st.rerun()
#                 else:
#                     st.error("Invalid credentials — check ID, name and password.")

#         # Demo hint
#         st.markdown(
#             "<p style='text-align:center; color:rgba(255,255,255,0.38); font-size:13px; margin-top:16px;'>"
#             "Demo: RES001 &nbsp;|&nbsp; Dr. Smith &nbsp;|&nbsp; genomics123</p>",
#             unsafe_allow_html=True
#         )

# # ─────────────────────────────────────────
# # MAIN APP
# # ─────────────────────────────────────────
 
# else:
 
#     # ── SIDEBAR ──────────────────────────
 
#     researcher_display = st.session_state.researcher_name or st.session_state.researcher_id
 
#     st.sidebar.markdown(f"""
#     <div class="sb-brand">🧬 <span class="scan">GenoScan</span></div>
#     <div class="sb-user">
#         <div class="sb-user-info">
#             <span class="sb-user-role">Researcher</span>
#             <span class="sb-user-name">{researcher_display}</span>
#         </div>
#     </div>
#     <hr class="sb-divider"/>
#     """, unsafe_allow_html=True)
 
#     nav_pages = [
#         "Dashboard",
#         "Patient Registration",
#         "SNP Upload",
#         "Prediction Results",
#         "Patient History",
#         "Model Comparison",
#     ]
 
#     for label in nav_pages:
#         if st.sidebar.button(label, key=f"nav_{label}", use_container_width=True):
#             st.session_state.page = label
#             st.rerun()
 
#     st.sidebar.markdown("<hr class='sb-divider'/>", unsafe_allow_html=True)
 
#     if st.sidebar.button("Sign Out", use_container_width=True):
#         st.session_state.logged_in = False
#         st.rerun()
 
#     # ── PAGE ROUTING ─────────────────────
 
#     page = st.session_state.page
 
#     # ═══════════════════════════
#     # DASHBOARD
#     # ═══════════════════════════
 
#     if page == "Dashboard":
 
#         conn = get_connection()
#         cursor = conn.cursor()
#         cursor.execute("SELECT COUNT(*) FROM patients")
#         patients = cursor.fetchone()[0]
#         cursor.execute("SELECT COUNT(*) FROM predictions")
#         predictions = cursor.fetchone()[0]
#         conn.close()

#         # Welcome banner
#         st.markdown(f"""
#         <div class="welcome-banner">
#             <h2>Welcome Back, {researcher_display} 👋</h2>
#             <p>Genetic analysis and fetal SNP prediction dashboard</p>
#         </div>
#         <style>
#         .outline-metric-row {{
#             display: flex;
#             gap: 28px;
#             margin-bottom: 28px;
#         }}
#         .outline-metric-card {{
#             background: #fff;
#             border-radius: 16px;
#             border: 2px solid #e5e7eb;
#             box-shadow: none;
#             padding: 28px 36px 20px 36px;
#             min-width: 180px;
#             flex: 1;
#             transition: border-color 0.18s, box-shadow 0.18s;
#             cursor: pointer;
#         }}
#         .outline-metric-card:hover {{
#             border-color: #f59e0b;
#             box-shadow: 0 4px 18px rgba(245,158,11,0.13);
#         }}
#         .outline-metric-label {{
#             color: #008080;
#             font-size: 13px;
#             font-weight: 700;
#             margin-bottom: 8px;
#             text-transform: uppercase;
#             letter-spacing: 0.7px;
#         }}
#         .outline-metric-value {{
#             color: #004c4c;
#             font-size: 34px;
#             font-weight: 800;
#         }}
#         </style>
#         <div class='outline-metric-row'>
#             <div class='outline-metric-card'>
#                 <div class='outline-metric-label'>Total Patients</div>
#                 <div class='outline-metric-value'>{patients}</div>
#             </div>
#             <div class='outline-metric-card'>
#                 <div class='outline-metric-label'>Predictions Made</div>
#                 <div class='outline-metric-value'>{predictions}</div>
#             </div>
#             <div class='outline-metric-card'>
#                 <div class='outline-metric-label'>Target SNP Markers</div>
#                 <div class='outline-metric-value'>10</div>
#             </div>
#         </div>
#         """, unsafe_allow_html=True)

#         # Model Status card

#         st.markdown('<div class="dash-card"><div class="dash-card-title">Model Status</div>', unsafe_allow_html=True)
#         m1, m2 = st.columns(2)
#         if os.path.exists("models/random_forest.pkl"):
#             m1.success("✅ Random Forest Model Loaded")
#         else:
#             m1.error("❌ Random Forest — not trained yet")
#         if os.path.exists("models/extra_trees.pkl"):
#             m2.success("✅ Extra Trees Model Loaded")
#         else:
#             m2.error("❌ Extra Trees — not trained yet")
#         st.markdown('</div>', unsafe_allow_html=True)

#         # Explanations for models
#         with st.expander("How do these models work?"):
#             st.markdown("""
#             **Random Forest** is an ensemble machine learning algorithm that builds multiple decision trees and merges their results to improve accuracy and control overfitting. Each tree is trained on a random subset of the data and features, and the final prediction is made by majority vote (classification) or averaging (regression).
            
#             **Extra Trees** (Extremely Randomized Trees) is similar to Random Forest but introduces more randomness when splitting nodes. Instead of searching for the best split, it selects splits randomly for each feature, which can lead to faster training and sometimes better generalization.
#             """)

#         # Weekly predictions graph
#         conn = get_connection()
#         df_pred = pd.read_sql_query("SELECT created_at FROM predictions", conn)
#         conn.close()
#         if not df_pred.empty:
#             df_pred['created_at'] = pd.to_datetime(df_pred['created_at'])
#             last_week = pd.Timestamp.now() - pd.Timedelta(days=7)
#             df_week = df_pred[df_pred['created_at'] >= last_week]
#             df_week['date'] = df_week['created_at'].dt.date
#             weekly_counts = df_week.groupby('date').size().reset_index(name='Predictions')
#             st.markdown("<div class='dash-card'><div class='dash-card-title'>Predictions This Week</div>", unsafe_allow_html=True)
#             st.line_chart(weekly_counts.set_index('date'))
#             st.markdown("</div>", unsafe_allow_html=True)
#         else:
#             st.info("No predictions made in the last week.")

#         # Project Info card
#         st.markdown("""
#         <div class="dash-card">
#             <div class="dash-card-title">Project Information</div>
#             <p><strong>About:</strong> This system predicts fetal genetic traits and disease risks using SNP markers.</p>
#             <p><strong>ML Models:</strong> Random Forest &nbsp;|&nbsp; Extra Trees (XGBoost fallback)</p>
#             <p><strong>Target SNP Markers:</strong> 10</p>
#         </div>
#         """, unsafe_allow_html=True)
 
#     elif page == "Patient Registration":
#         st.title("Patient Registration")
#         st.info("Patient registration form coming soon.")
 
#     elif page == "SNP Upload":
#         st.title("SNP Upload")
#         st.info("SNP file upload coming soon.")
 
#     elif page == "Prediction Results":
#         st.title("Prediction Results")
#         st.info("Prediction results viewer coming soon.")
 
#     elif page == "Patient History":
#         st.title("Patient History")
#         st.info("Patient history table coming soon.")
 
#     elif page == "Model Comparison":
#         st.title("Model Comparison")
#         st.info("Model comparison charts coming soon.")






import streamlit as st


from database.db_manager import init_database, get_connection, validate_login
import os
import pandas as pd
import numpy as np
import streamlit.components.v1 as components
from datetime import datetime

# ─────────────────────────────────
# PAGE FUNCTIONS
# ─────────────────────────────────

def dashboard_page():
    # Metrics
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM patients")
    patients = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM predictions")
    predictions = cursor.fetchone()[0]
    conn.close()

    st.markdown(f"""
    <div class="welcome-banner">
        <h2>Welcome Back, {st.session_state.researcher_name} 👋</h2>
        <p>Genetic analysis and fetal SNP prediction dashboard</p>
    </div>
    """, unsafe_allow_html=True)

    # Metrics row
    st.markdown("""
    <div class='outline-metric-row'>
        <div class='outline-metric-card'>
            <div class='outline-metric-label'>Total Patients</div>
            <div class='outline-metric-value'>{}</div>
        </div>
        <div class='outline-metric-card'>
            <div class='outline-metric-label'>Predictions Made</div>
            <div class='outline-metric-value'>{}</div>
        </div>
        <div class='outline-metric-card'>
            <div class='outline-metric-label'>Target SNP Markers</div>
            <div class='outline-metric-value'>10</div>
        </div>
    </div>
    """.format(patients, predictions), unsafe_allow_html=True)

    # Model status
    st.markdown('<div class="dash-card"><div class="dash-card-title">Model Status</div>', unsafe_allow_html=True)
    m1, m2 = st.columns(2)
    if os.path.exists("models/random_forest.pkl"):
        m1.success("✅ Random Forest Model Loaded")
    else:
        m1.error("❌ Random Forest — not trained yet")
    if os.path.exists("models/extra_trees.pkl"):
        m2.success("✅ Extra Trees Model Loaded")
    else:
        m2.error("❌ Extra Trees — not trained yet")
    st.markdown('</div>', unsafe_allow_html=True)

    # TODO: Add ApexCharts risk distribution and retrain button

def patient_registration_page():
    st.title("Patient Registration")
    st.info("Patient registration form coming soon.")

def snp_upload_page():
    st.title("SNP Upload")
    st.info("SNP file upload coming soon.")

def prediction_results_page():
    st.title("Prediction Results")
    st.info("Prediction results viewer coming soon.")

def patient_history_page():
    st.title("Patient History")
    st.info("Patient history table coming soon.")

def model_comparison_page():
    st.title("Model Comparison")
    st.info("Model comparison charts coming soon.")


# ─────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────

st.set_page_config(
    page_title="GenoScan – Genetic Research Platform",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────
# INITIALIZE DATABASE
# ─────────────────────────────────

init_database()

# ─────────────────────────────────
# SESSION STATE
# ─────────────────────────────────

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "researcher_id" not in st.session_state:
    st.session_state.researcher_id = ""

if "researcher_name" not in st.session_state:
    st.session_state.researcher_name = ""

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# ─────────────────────────────────
# LOGIN PAGE
# ─────────────────────────────────


# ─────────────────────────────────
# LOGIN PAGE (STATIC, PROFESSIONAL)
# ─────────────────────────────────
if not st.session_state.logged_in:
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    body, html, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif !important;
        background: linear-gradient(160deg, #00a8a8 0%, #007575 60%, #004d4d 100%) !important;
        height: 100vh !important;
        overflow: hidden !important;
    }
    [data-testid="stSidebar"] { display: none !important; }
    [data-testid="stAppViewBlockContainer"] {
        background: transparent !important;
        box-shadow: none !important;
        border-radius: 0 !important;
        margin: 0 !important;
        padding: 0 !important;
        height: 100vh !important;
        overflow: hidden !important;
    }
    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
        height: 100vh !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }
    [data-testid="stForm"] {
        background: #fff !important;
        padding: 44px 48px !important;
        border-radius: 22px !important;
        box-shadow: 0 8px 48px rgba(0,0,0,0.18) !important;
        width: 100% !important;
        max-width: 420px !important;
        border: none !important;
    }
    [data-testid="stForm"] label {
        color: #007575 !important;
        font-size: 12px !important;
        font-weight: 600 !important;
        letter-spacing: 0.7px !important;
        text-transform: uppercase !important;
    }
    [data-testid="stForm"] .stFormSubmitButton > button {
        width: 100% !important;
        background: linear-gradient(90deg, #f5a623 0%, #fb923c 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 14px !important;
        height: 54px !important;
        font-weight: 700 !important;
        font-size: 17px !important;
        margin-top: 6px !important;
        box-shadow: 0 8px 28px rgba(245,158,11,0.18) !important;
        transition: all 0.2s ease !important;
    }
    [data-testid="stForm"] .stFormSubmitButton > button:hover {
        background: linear-gradient(90deg, #fbbf24 0%, #f97316 100%) !important;
        transform: translateY(-1px) !important;
        box-shadow: 0 10px 32px rgba(245,158,11,0.22) !important;
    }
    </style>
    """, unsafe_allow_html=True)
    # Centered card
    _, col, _ = st.columns([1, 1.5, 1])
    with col:
        st.markdown("""
        <div style="text-align:center; margin-bottom:30px; padding-top:0;">
            <i class="fa-solid fa-dna" style="font-size:38px;color:#00a8a8;margin-bottom:8px;"></i>
            <h1 style="color:#007575;font-weight:800;font-size:32px;margin:0;">Genetic Research Platform</h1>
            <p style="color:#555;font-size:15px;margin-top:8px;">SNP Analysis &amp; Fetal Trait Prediction</p>
        </div>
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
        """, unsafe_allow_html=True)
        with st.form("login_form"):
            researcher_id = st.text_input("Researcher ID", placeholder="RES001 / RES002 / RES003")
            password = st.text_input("Password", type="password", placeholder="genomics123")
            name = st.text_input("Your Name", placeholder="Dr. Smith")
            submitted = st.form_submit_button("Sign In →", use_container_width=True)
            if submitted:
                # Only ID and password are required for login per schema
                if validate_login(researcher_id, password):
                    st.session_state.logged_in = True
                    st.session_state.researcher_id = researcher_id
                    st.session_state.researcher_name = name
                    st.rerun()
                else:
                    st.error("Invalid credentials — check ID and password.")
        st.markdown("""
        <p style='text-align:center; color:#888; font-size:13px; margin-top:16px;'>
        IDs: RES001 / RES002 / RES003<br>Password: genomics123</p>
        """, unsafe_allow_html=True)
    st.stop()


# ─────────────────────────────────
# SIDEBAR
# ─────────────────────────────────


# ─────────────────────────────────
# SIDEBAR (FIXED, PROFESSIONAL)
# ─────────────────────────────────

sidebar_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #00a8a8 0%, #007575 60%, #004d4d 100%) !important;
    min-width: 260px !important;
    max-width: 260px !important;
    padding-top: 0 !important;
    box-shadow: 2px 0 16px rgba(0,0,0,0.04);
}
.sb-brand {
    display: block;
    padding: 24px 18px 16px 18px;
    font-size: 22px;
    font-weight: 800;
    color: white !important;
    background: rgba(0,0,0,0.13);
    border-bottom: 1px solid rgba(255,255,255,0.10);
    margin: 0;
    line-height: 1.2;
    letter-spacing: -0.5px;
}
.sb-user {
    padding: 18px 18px 8px 18px;
    color: #fff;
    font-size: 13px;
    font-weight: 500;
}
.sb-divider {
    border: none;
    border-top: 1px solid rgba(255,255,255,0.13);
    margin: 10px 0 4px 0;
}
.sb-nav-btn {
    width: 100%;
    background: transparent;
    color: #fff;
    border: none;
    border-left: 4px solid transparent;
    border-radius: 0;
    text-align: left;
    padding: 13px 24px 13px 22px;
    font-size: 15px;
    font-weight: 600;
    margin-bottom: 2px;
    transition: all 0.15s;
    cursor: pointer;
}
.sb-nav-btn.active, .sb-nav-btn:active {
    background: rgba(245,166,35,0.13);
    color: #f5a623;
    border-left: 4px solid #f5a623;
    padding-left: 26px;
}
.sb-nav-btn:hover {
    background: rgba(245,166,35,0.10);
    color: #f5a623;
    border-left: 4px solid #f5a623;
    padding-left: 26px;
}
.sb-signout {
    width: 100%;
    background: transparent;
    color: #fff;
    border: none;
    text-align: left;
    padding: 13px 24px 13px 22px;
    font-size: 15px;
    font-weight: 600;
    margin-top: 18px;
    border-radius: 0;
    cursor: pointer;
    transition: color 0.15s;
}
.sb-signout:hover {
    color: #f5a623;
}
</style>
"""
st.sidebar.markdown(sidebar_css, unsafe_allow_html=True)
st.sidebar.markdown('<div class="sb-brand"><i class="fa-solid fa-dna" style="color:#f5a623;margin-right:8px;"></i>GenoScan</div>', unsafe_allow_html=True)
st.sidebar.markdown(f'<div class="sb-user">Researcher: <b>{st.session_state.researcher_name or st.session_state.researcher_id}</b></div>', unsafe_allow_html=True)
st.sidebar.markdown('<hr class="sb-divider"/>', unsafe_allow_html=True)

nav_pages = [
    "Dashboard",
    "Patient Registration",
    "SNP Upload",
    "Prediction Results",
    "Patient History",
    "Model Comparison"
]


for page_name in nav_pages:
    active = (st.session_state.page == page_name)
    btn = st.sidebar.button(page_name, key=f"nav_{page_name}", use_container_width=True)
    btn_class = "sb-nav-btn active" if active else "sb-nav-btn"
    st.sidebar.markdown(f'<button class="{btn_class}">{page_name}</button>', unsafe_allow_html=True)
    if btn:
        st.session_state.page = page_name
        st.rerun()

st.sidebar.markdown('<hr class="sb-divider"/>', unsafe_allow_html=True)
signout = st.sidebar.button("Sign Out", key="signout", use_container_width=True)
st.sidebar.markdown('<button class="sb-signout">Sign Out</button>', unsafe_allow_html=True)
if signout:
    st.session_state.logged_in = False
    st.rerun()


# ─────────────────────────────────
# PAGE ROUTER
# ─────────────────────────────────

page = st.session_state.page

if page == "Dashboard":
    dashboard_page()

elif page == "Patient Registration":
    patient_registration_page()

elif page == "SNP Upload":
    snp_upload_page()

elif page == "Prediction Results":
    prediction_results_page()

elif page == "Patient History":
    patient_history_page()

elif page == "Model Comparison":
    model_comparison_page()