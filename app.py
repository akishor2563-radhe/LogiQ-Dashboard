import streamlit as st
import pandas as pd
import plotly.express as px
import os

# ==========================================
# PAGE CONFIG & SENIOR EXECUTIVE DARK UI
# ==========================================
st.set_page_config(
    page_title="LogiQ | Supply Chain & Logistics Analytics",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    /* Smooth Keyframe Animations */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(14px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes pulseGlow {
        0%, 100% { filter: drop-shadow(0 0 6px rgba(56, 189, 248, 0.55)); }
        50% { filter: drop-shadow(0 0 14px rgba(129, 140, 248, 0.9)); }
    }
    @keyframes roadDash {
        0% { stroke-dashoffset: 24; }
        100% { stroke-dashoffset: 0; }
    }

    /* Base Dark Navy Background */
    .stApp {
        background: radial-gradient(circle at top right, #111C35 0%, #0B1120 45%, #070B14 100%);
        color: #F8FAFC !important;
    }
    [data-testid="stSidebar"] {
        background-color: #0F172A !important;
        border-right: 1px solid #1E293B;
    }

    /* Sidebar Truck Glow Animation */
    .truck-wrap {
        text-align: center;
        padding: 8px 0 12px 0;
        animation: fadeInUp 0.5s ease;
    }
    .truck-svg {
        animation: pulseGlow 2.8s infinite ease-in-out;
    }
    .speed-line {
        stroke-dasharray: 8 6;
        animation: roadDash 0.9s linear infinite;
    }

    /* Dropdown Slicers (High Contrast) */
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] label p,
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
        color: #F8FAFC !important;
        font-weight: 700 !important;
        font-size: 0.85rem !important;
        letter-spacing: 0.3px;
    }
    [data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background-color: #1E293B !important;
        border: 1px solid #38BDF8 !important;
        border-radius: 8px !important;
        color: #FFFFFF !important;
    }
    [data-testid="stSidebar"] div[data-baseweb="select"] span,
    [data-testid="stSidebar"] div[data-baseweb="select"] div {
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }
    [data-testid="stSidebar"] div[data-baseweb="select"] svg {
        fill: #38BDF8 !important;
        color: #38BDF8 !important;
    }
    ul[role="listbox"], div[data-baseweb="popover"] > div {
        background-color: #1E293B !important;
        border: 1px solid #38BDF8 !important;
    }
    ul[role="listbox"] li, li[role="option"] {
        background-color: #1E293B !important;
        color: #FFFFFF !important;
    }
    li[role="option"]:hover, li[role="option"][aria-selected="true"] {
        background-color: #0284C7 !important;
        color: #FFFFFF !important;
    }

    /* Navigation Pill Buttons */
    [data-testid="stSidebar"] .stButton > button {
        width: 100%;
        text-align: left;
        background-color: #111C35;
        color: #E2E8F0 !important;
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 10px 14px;
        font-weight: 700;
        font-size: 0.88rem;
        transition: all 0.25s ease;
    }
    [data-testid="stSidebar"] .stButton > button:hover {
        border-color: #38BDF8;
        color: #38BDF8 !important;
        background-color: #162447;
        transform: translateX(4px);
    }
    [data-testid="stSidebar"] .stButton > button[kind="primary"] {
        background: linear-gradient(90deg, #0284C7, #4F46E5);
        color: #FFFFFF !important;
        border: 1px solid #38BDF8;
        box-shadow: 0 0 16px rgba(56, 189, 248, 0.45);
    }

    /* Custom Bold Animated KPI Card */
    .kpi-card {
        background: linear-gradient(145deg, #13203D, #0D162B);
        border: 1px solid #263A63;
        border-left: 4px solid #38BDF8;
        border-radius: 12px;
        padding: 14px 16px;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.45);
        transition: all 0.25s ease;
        animation: fadeInUp 0.55s ease;
        margin-bottom: 10px;
    }
    .kpi-card:hover {
        transform: translateY(-4px);
        border-color: #38BDF8;
        box-shadow: 0 10px 24px rgba(56, 189, 248, 0.22);
    }
    .kpi-label {
        color: #CBD5E1;
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        margin-bottom: 6px;
    }
    .kpi-value {
        color: #FFFFFF;
        font-size: 1.55rem;
        font-weight: 800;
        line-height: 1.2;
        letter-spacing: -0.3px;
    }

    /* Hero Cover Box */
    .hero-box {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 55%, #0F172A 100%);
        border: 1px solid #334155;
        border-top: 3px solid #38BDF8;
        border-radius: 16px;
        padding: 36px 28px;
        margin-bottom: 24px;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.45);
        animation: fadeInUp 0.5s ease;
    }
    .hero-title {
        background: linear-gradient(90deg, #38BDF8, #818CF8, #34D399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.5rem;
        font-weight: 900;
        letter-spacing: -0.5px;
        margin-bottom: 8px;
    }

    /* Team Cards */
    .team-card {
        background: linear-gradient(145deg, #111C35, #0D1528);
        border: 1px solid #263A63;
        border-top: 3px solid #38BDF8;
        border-radius: 12px;
        padding: 16px 12px;
        margin-bottom: 12px;
        text-align: center;
        transition: all 0.25s ease;
        animation: fadeInUp 0.6s ease;
    }
    .team-card:hover {
        transform: translateY(-4px);
        border-color: #818CF8;
        box-shadow: 0 8px 20px rgba(129, 140, 248, 0.25);
    }

    /* Question & Solution Boxes */
    .q-box {
        background-color: #1E293B;
        border-left: 4px solid #FBBF24;
        padding: 9px 13px;
        border-radius: 8px;
        font-weight: 700;
        font-size: 0.9rem;
        color: #FFFFFF;
        margin-bottom: 6px;
        animation: fadeInUp 0.45s ease;
    }
    .s-box {
        background-color: #064E3B;
        border-left: 4px solid #10B981;
        padding: 9px 13px;
        border-radius: 8px;
        color: #ECFDF5;
        font-size: 0.84rem;
        margin-top: 4px;
        margin-bottom: 20px;
        animation: fadeInUp 0.55s ease;
    }
</style>
""", unsafe_allow_html=True)

# Helper for Bold High-Contrast KPI Cards
def kpi_card(col, icon, label, value, accent="#38BDF8"):
    col.markdown(f"""
    <div class="kpi-card" style="border-left-color: {accent};">
        <div class="kpi-label">{icon} {label}</div>
        <div class="kpi-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)

# High-Contrast Plotly Layout
def style_fig(fig, x_title=None, y_title=None, height=320):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(17,28,53,0.65)",
        font=dict(color="#F8FAFC", size=12),
        title_font=dict(color="#FFFFFF", size=14),
        legend=dict(font=dict(color="#F8FAFC", size=11), bgcolor="rgba(0,0,0,0)"),
        coloraxis_colorbar=dict(tickfont=dict(color="#F8FAFC"), title_font=dict(color="#F8FAFC")),
        margin=dict(l=20, r=20, t=36, b=20),
        height=height,
        xaxis=dict(
            title=x_title if x_title else None,
            title_font=dict(color="#F8FAFC", size=12),
            tickfont=dict(color="#E2E8F0", size=11),
            gridcolor="rgba(148,163,184,0.18)",
            showline=True,
            linecolor="#475569"
        ),
        yaxis=dict(
            title=y_title if y_title else None,
            title_font=dict(color="#F8FAFC", size=12),
            tickfont=dict(color="#E2E8F0", size=11),
            gridcolor="rgba(148,163,184,0.18)",
            showline=True,
            linecolor="#475569"
        )
    )
    return fig

# ==========================================
# DATA LOADING
# ==========================================
@st.cache_data(show_spinner="Loading LogiQ datasets...")
def load_all_data():
    csv_map = {
        "regions": "01_service_regions_cleaned_final.csv",
        "hubs": "02_Warehouse_hubs_clean.csv",
        "carriers": "03_carrier_partners_cleandata .csv",
        "fleet": "04_Fleetvehicle_1.csv",
        "clients": "05_enterprise_clients_final_updated.csv",
        "routes": "06_freight_routes_Final.csv",
        "shipments": "07_Updated_Shipment_Manifest_Clean.csv",
        "parcels": "08_clean_fact_parcel_13cols.csv",
        "invoices": "09_freight_invoices_filled.csv",
        "telemetry": "10_hub_scan_telemetry Cleaned.csv",
    }
    data, missing = {}, []
    for k, fname in csv_map.items():
        if os.path.exists(fname):
            data[k] = pd.read_csv(fname, low_memory=False)
        else:
            data[k] = pd.DataFrame()
            missing.append(fname)
    return data, missing

def get_col(df, keywords):
    if df is None or df.empty:
        return None
    cols_lower = {c.lower().strip(): c for c in df.columns}
    for kw in keywords:
        if kw.lower() in cols_lower:
            return cols_lower[kw.lower()]
    for kw in keywords:
        for cl, orig in cols_lower.items():
            if kw.lower() in cl:
                return orig
    return None

def render_empty(msg):
    st.info(f"ℹ️ {msg}")

data, missing_files = load_all_data()
regions_df = data["regions"]
hubs_df = data["hubs"]
carriers_df = data["carriers"]
fleet_df = data["fleet"]
clients_df = data["clients"]
routes_df = data["routes"]
shipments_df = data["shipments"]
parcels_df = data["parcels"]
invoices_df = data["invoices"]
telemetry_df = data["telemetry"]

if "active_page" not in st.session_state:
    st.session_state["active_page"] = "home"

NAV_ITEMS = [
    ("home", "🏠  Home & Team"),
    ("exec", "📊  Executive Overview"),
    ("carrier", "🚛  Carrier SLA & Routes"),
    ("hub", "🏭  Hub Dwell & Telemetry"),
    ("billing", "💰  Billing, Clients & Cargo"),
]

# Pre-detect slicer columns
prio_col = get_col(shipments_df, ["service_priority", "priority"])
pay_col = get_col(invoices_df, ["payment_status", "inv_status", "status"])
mode_col = get_col(carriers_df, ["transport_mode", "mode"])

sel_prio, sel_pay, sel_mode = "All", "All", "All"

# ==========================================
# SIDEBAR: ANIMATED TRUCK + NAV + CONDITIONAL SLICERS
# ==========================================
with st.sidebar:
    st.markdown("""
    <div class="truck-wrap">
        <svg class="truck-svg" width="150" height="72" viewBox="0 0 180 80" fill="none" xmlns="http://www.w3.org/2000/svg">
            <!-- Animated speed / road lines -->
            <line class="speed-line" x1="8" y1="66" x2="172" y2="66" stroke="#38BDF8" stroke-width="2" stroke-opacity="0.45"/>
            <line class="speed-line" x1="6" y1="28" x2="26" y2="28" stroke="#818CF8" stroke-width="2.5" stroke-linecap="round"/>
            <line class="speed-line" x1="2" y1="38" x2="20" y2="38" stroke="#38BDF8" stroke-width="2" stroke-linecap="round"/>
            <!-- Cargo Trailer -->
            <rect x="28" y="14" width="76" height="38" rx="6" fill="url(#trailerGrad)" stroke="#38BDF8" stroke-width="2.5"/>
            <!-- Data Bars inside trailer -->
            <rect x="40" y="34" width="7" height="10" rx="1.5" fill="#38BDF8"/>
            <rect x="52" y="28" width="7" height="16" rx="1.5" fill="#818CF8"/>
            <rect x="64" y="22" width="7" height="22" rx="1.5" fill="#34D399"/>
            <line x1="78" y1="25" x2="94" y2="25" stroke="#E2E8F0" stroke-width="2" stroke-linecap="round"/>
            <line x1="78" y1="33" x2="90" y2="33" stroke="#94A3B8" stroke-width="2" stroke-linecap="round"/>
            <!-- Truck Cabin -->
            <path d="M104 24H132L152 38V52H104V24Z" fill="#1E293B" stroke="#38BDF8" stroke-width="2.5" stroke-linejoin="round"/>
            <!-- Windshield -->
            <path d="M112 29H129L141 38H112V29Z" fill="#38BDF8" fill-opacity="0.4"/>
            <!-- Headlight Glow -->
            <circle cx="152" cy="46" r="3" fill="#FBBF24"/>
            <path d="M155 44L172 38V54L155 48Z" fill="#FBBF24" fill-opacity="0.18"/>
            <!-- Wheels -->
            <circle cx="48" cy="54" r="8.5" fill="#0B1120" stroke="#38BDF8" stroke-width="2.8"/>
            <circle cx="48" cy="54" r="3" fill="#818CF8"/>
            <circle cx="86" cy="54" r="8.5" fill="#0B1120" stroke="#38BDF8" stroke-width="2.8"/>
            <circle cx="86" cy="54" r="3" fill="#818CF8"/>
            <circle cx="134" cy="54" r="8.5" fill="#0B1120" stroke="#38BDF8" stroke-width="2.8"/>
            <circle cx="134" cy="54" r="3" fill="#818CF8"/>
            <defs>
                <linearGradient id="trailerGrad" x1="28" y1="14" x2="104" y2="52" gradientUnits="userSpaceOnUse">
                    <stop stop-color="#0F172A"/>
                    <stop offset="1" stop-color="#1E293B"/>
                </linearGradient>
            </defs>
        </svg>
        <div style="font-size:1.4rem; font-weight:900; color:#38BDF8; letter-spacing:0.6px; margin-top:2px;">LogiQ Control</div>
        <div style="font-size:0.74rem; color:#CBD5E1; font-weight:600;">Senior Analytics Suite</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("<div style='font-size:0.72rem; font-weight:800; color:#94A3B8; letter-spacing:1.2px; margin-bottom:8px;'>🧭 NAVIGATION</div>", unsafe_allow_html=True)
    for key, label in NAV_ITEMS:
        btn_type = "primary" if st.session_state["active_page"] == key else "secondary"
        if st.button(label, key=f"nav_{key}", type=btn_type, width="stretch"):
            st.session_state["active_page"] = key
            st.rerun()

    # HIDE GLOBAL SLICERS ON HOME PAGE
    if st.session_state["active_page"] != "home":
        st.markdown("---")
        st.markdown("<div style='font-size:0.72rem; font-weight:800; color:#94A3B8; letter-spacing:1.2px; margin-bottom:8px;'>🎛️ GLOBAL SLICERS</div>", unsafe_allow_html=True)

        if prio_col:
            p_opts = ["All"] + sorted(shipments_df[prio_col].dropna().astype(str).unique().tolist())
            sel_prio = st.selectbox("⚡ Service Priority", p_opts, index=0)

        if pay_col:
            pay_opts = ["All"] + sorted(invoices_df[pay_col].dropna().astype(str).unique().tolist())
            sel_pay = st.selectbox("💳 Payment Status", pay_opts, index=0)

        if mode_col:
            m_opts = ["All"] + sorted(carriers_df[mode_col].dropna().astype(str).unique().tolist())
            sel_mode = st.selectbox("🚛 Transport Mode", m_opts, index=0)

    if missing_files:
        st.warning(f"Missing {len(missing_files)} CSV(s)")

# ==========================================
# CROSS-TABLE FILTERING
# ==========================================
f_shipments = shipments_df.copy()
f_carriers = carriers_df.copy()
f_invoices = invoices_df.copy()
f_parcels = parcels_df.copy()
f_telemetry = telemetry_df.copy()

if sel_prio != "All" and prio_col:
    f_shipments = f_shipments[f_shipments[prio_col].astype(str) == sel_prio]

if sel_mode != "All" and mode_col:
    f_carriers = f_carriers[f_carriers[mode_col].astype(str) == sel_mode]
    s_car = get_col(f_shipments, ["carrier_id"])
    c_car = get_col(f_carriers, ["carrier_id"])
    if s_car and c_car:
        f_shipments = f_shipments[f_shipments[s_car].isin(f_carriers[c_car])]

if sel_pay != "All" and pay_col:
    f_invoices = f_invoices[f_invoices[pay_col].astype(str) == sel_pay]

s_id = get_col(f_shipments, ["shipment_id"])
p_sid = get_col(f_parcels, ["shipment_id"])
t_sid = get_col(f_telemetry, ["shipment_id"])
if (sel_prio != "All" or sel_mode != "All") and s_id:
    valid_sids = set(f_shipments[s_id].dropna())
    if p_sid:
        f_parcels = f_parcels[f_parcels[p_sid].isin(valid_sids)]
    if t_sid:
        f_telemetry = f_telemetry[f_telemetry[t_sid].isin(valid_sids)]

page = st.session_state["active_page"]

# ==========================================
# PAGE 0: HOME & 10-MEMBER TEAM (NO SLICERS)
# ==========================================
if page == "home":
    st.markdown("""
    <div class="hero-box">
        <div class="hero-title">🚚 LogiQ — Supply Chain & Logistics Analytics</div>
        <p style="color:#E2E8F0; font-size:1.12rem; font-weight:600; margin-bottom:6px;">
            End-to-End SDLC Capstone Project • Webskitters Academy
        </p>
        <p style="color:#94A3B8; font-size:0.95rem;">
            10 Cleaned Operational Datasets (~510,000+ Rows) • Executive KPIs & Actionable Business Insights
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 👥 Project Team (10 Members)")
    team_members = [
        ("A Kishor", "Website Design & Streamlit"),
        ("Anushka", "Website Design & UI"),
        ("Aishi", "Website Design & Layout"),
        ("Samrat", "Website Design & Styling"),
        ("Saswata", "Data Modeling & Schema"),
        ("Ankita", "Data Modeling & SQL"),
        ("Abhijit", "Data Modeling & ETL"),
        ("Deepak", "Insights & KPI Analysis"),
        ("Akash", "Insights & Reporting"),
        ("Sourav", "Insights & Storytelling"),
    ]
    cols = st.columns(5)
    for i, (name, role) in enumerate(team_members):
        with cols[i % 5]:
            st.markdown(f"""
            <div class="team-card">
                <div style="font-size:1.08rem; font-weight:800; color:#FFFFFF;">{name}</div>
                <div style="font-size:0.78rem; color:#38BDF8; font-weight:600; margin-top:4px;">{role}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    k1, k2, k3, k4, k5, k6 = st.columns(6)
    kpi_card(k1, "🌍", "Regions", f"{len(regions_df):,}", "#38BDF8")
    kpi_card(k2, "🏭", "Warehouse Hubs", f"{len(hubs_df):,}", "#818CF8")
    kpi_card(k3, "🤝", "Carriers", f"{len(f_carriers):,}", "#34D399")
    kpi_card(k4, "🚚", "Fleet Vehicles", f"{len(fleet_df):,}", "#FBBF24")
    kpi_card(k5, "📦", "Shipments", f"{len(f_shipments):,}", "#38BDF8")
    kpi_card(k6, "📬", "Parcels", f"{len(f_parcels):,}", "#F472B6")

# ==========================================
# PAGE 1: EXECUTIVE OVERVIEW
# ==========================================
elif page == "exec":
    st.markdown("## 📊 Executive Network Overview")
    inv_amt = get_col(f_invoices, ["total_amount", "invoice_total", "grand_total", "billed", "amount"])
    total_rev = pd.to_numeric(f_invoices[inv_amt], errors="coerce").sum() if inv_amt else 0.0
    status_col = get_col(f_shipments, ["delivery_status", "shipment_status", "status", "sla"])
    otd_pct = (f_shipments[status_col].astype(str).str.lower().str.contains("on-time|on time|delivered").mean() * 100) if status_col and not f_shipments.empty else 0.0

    k1, k2, k3, k4, k5, k6 = st.columns(6)
    kpi_card(k1, "📦", "Shipments", f"{len(f_shipments):,}", "#38BDF8")
    kpi_card(k2, "📬", "Parcels", f"{len(f_parcels):,}", "#818CF8")
    kpi_card(k3, "🏭", "Active Hubs", f"{len(hubs_df):,}", "#34D399")
    kpi_card(k4, "🏢", "Clients", f"{len(clients_df):,}", "#FBBF24")
    kpi_card(k5, "⏱️", "OTD Rate", f"{otd_pct:.1f}%", "#10B981")
    kpi_card(k6, "💰", "Billed Rev", f"₹{total_rev/1e7:,.2f} Cr" if total_rev >= 1e7 else f"₹{total_rev:,.0f}", "#F472B6")

    st.markdown("---")
    r1c1, r1c2 = st.columns(2)
    with r1c1:
        st.markdown('<div class="q-box">❓ How is shipment volume distributed across service priorities?</div>', unsafe_allow_html=True)
        if prio_col and not f_shipments.empty:
            df_c = f_shipments[prio_col].value_counts().reset_index()
            df_c.columns = ["Priority", "Count"]
            fig = px.pie(df_c, names="Priority", values="Count", hole=0.5, color_discrete_sequence=["#38BDF8", "#818CF8", "#34D399", "#FBBF24", "#F472B6"])
            st.plotly_chart(style_fig(fig), width="stretch")
            st.markdown(f'<div class="s-box">✅ <b>Solution:</b> Allocate express sortation capacity to protect SLA targets on <b>{df_c.iloc[0]["Priority"]}</b> orders.</div>', unsafe_allow_html=True)
        else:
            render_empty("Priority column not found.")

    with r1c2:
        st.markdown('<div class="q-box">❓ What is the delivery status breakdown across all shipments?</div>', unsafe_allow_html=True)
        if status_col and not f_shipments.empty:
            df_c = f_shipments[status_col].astype(str).value_counts().head(8).reset_index()
            df_c.columns = ["Status", "Count"]
            fig = px.bar(df_c, x="Status", y="Count", text_auto=True, color="Count", color_continuous_scale="Tealgrn")
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Delivery Status", "Shipments"), width="stretch")
            st.markdown(f'<div class="s-box">✅ <b>Solution:</b> On-time/delivered share is <b>{otd_pct:.1f}%</b>. Escalate delayed lanes daily.</div>', unsafe_allow_html=True)
        else:
            render_empty("Status column not found.")

    r2c1, r2c2 = st.columns(2)
    with r2c1:
        st.markdown('<div class="q-box">❓ How many warehouse hubs are currently Active vs Constrained?</div>', unsafe_allow_html=True)
        h_stat = get_col(hubs_df, ["operational_status", "status"])
        if h_stat and not hubs_df.empty:
            df_c = hubs_df[h_stat].astype(str).value_counts().reset_index()
            df_c.columns = ["Status", "Hubs"]
            fig = px.bar(df_c, x="Status", y="Hubs", text_auto=True, color="Status", color_discrete_sequence=["#10B981", "#F59E0B", "#EF4444", "#38BDF8"])
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Operational Status", "Number of Hubs"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Re-route overflow parcels from maintenance or congested hubs.</div>', unsafe_allow_html=True)
        else:
            render_empty("Hub status column not found.")

    with r2c2:
        st.markdown('<div class="q-box">❓ Which client account tiers make up our enterprise portfolio?</div>', unsafe_allow_html=True)
        c_tier = get_col(clients_df, ["account_tier", "tier"])
        if c_tier and not clients_df.empty:
            df_c = clients_df[c_tier].astype(str).value_counts().reset_index()
            df_c.columns = ["Tier", "Clients"]
            fig = px.pie(df_c, names="Tier", values="Clients", hole=0.45, color_discrete_sequence=px.colors.qualitative.Set2)
            st.plotly_chart(style_fig(fig), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Assign dedicated account managers to top-tier SLA contracts.</div>', unsafe_allow_html=True)
        else:
            render_empty("Client tier column not found.")

    r3c1, r3c2 = st.columns(2)
    with r3c1:
        st.markdown('<div class="q-box">❓ Which industry verticals generate the largest client base?</div>', unsafe_allow_html=True)
        c_ind = get_col(clients_df, ["industry_vertical", "industry"])
        if c_ind and not clients_df.empty:
            df_c = clients_df[c_ind].astype(str).value_counts().head(8).reset_index()
            df_c.columns = ["Industry", "Clients"]
            fig = px.bar(df_c, x="Clients", y="Industry", orientation="h", color="Clients", color_continuous_scale="Blues")
            fig.update_layout(yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(style_fig(fig, "Clients", "Industry Vertical"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Build specialized cargo handling SOPs for leading verticals.</div>', unsafe_allow_html=True)
        else:
            render_empty("Industry vertical column not found.")

    with r3c2:
        st.markdown('<div class="q-box">❓ What is the fleet fuel mix across commercial vehicles?</div>', unsafe_allow_html=True)
        f_col = get_col(fleet_df, ["fuel_type", "fuel"])
        if f_col and not fleet_df.empty:
            df_c = fleet_df[f_col].astype(str).value_counts().reset_index()
            df_c.columns = ["Fuel Type", "Vehicles"]
            fig = px.bar(df_c, x="Fuel Type", y="Vehicles", text_auto=True, color="Fuel Type", color_discrete_sequence=["#10B981", "#38BDF8", "#64748B", "#F59E0B"])
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Fuel Type", "Vehicles"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Expand EV/CNG share on short-haul city transfers to cut fuel costs.</div>', unsafe_allow_html=True)
        else:
            render_empty("Fuel type column not found.")

# ==========================================
# PAGE 2: CARRIER SLA & ROUTES
# ==========================================
elif page == "carrier":
    st.markdown("## 🚛 Carrier SLA & Route Bottlenecks")
    score_col = get_col(f_carriers, ["benchmark", "reliability", "sla_score", "score", "rating", "sla"])
    sla_days = get_col(f_carriers, ["sla_transit_days", "sla_days", "transit_days", "days"])
    dist_col = get_col(routes_df, ["distance_km", "distance", "dist"])
    hrs_col = get_col(routes_df, ["standard_transit_hrs", "transit_hrs", "standard_transit_hours", "transit_hours", "hrs", "hours"])
    risk_col = get_col(routes_df, ["risk_level", "risk"])

    avg_score = pd.to_numeric(f_carriers[score_col], errors="coerce").mean() if score_col else 0.0
    avg_sla = pd.to_numeric(f_carriers[sla_days], errors="coerce").mean() if sla_days else 0.0
    avg_dist = pd.to_numeric(routes_df[dist_col], errors="coerce").mean() if dist_col else 0.0

    k1, k2, k3, k4, k5, k6 = st.columns(6)
    kpi_card(k1, "🤝", "Carriers", f"{len(f_carriers):,}", "#38BDF8")
    kpi_card(k2, "🗺️", "Freight Routes", f"{len(routes_df):,}", "#818CF8")
    kpi_card(k3, "⭐", "Avg SLA Score", f"{avg_score:.2f}", "#FBBF24")
    kpi_card(k4, "📅", "Avg SLA Days", f"{avg_sla:.1f} d", "#34D399")
    kpi_card(k5, "📏", "Avg Distance", f"{avg_dist:,.0f} km", "#38BDF8")
    kpi_card(k6, "Modes", "Modes", f"{f_carriers[mode_col].nunique() if mode_col else 0}", "#F472B6")

    st.markdown("---")
    r1c1, r1c2 = st.columns(2)
    with r1c1:
        st.markdown('<div class="q-box">❓ Which transport modes dominate our carrier partner network?</div>', unsafe_allow_html=True)
        if mode_col and not f_carriers.empty:
            df_c = f_carriers[mode_col].astype(str).value_counts().reset_index()
            df_c.columns = ["Mode", "Carriers"]
            fig = px.bar(df_c, x="Mode", y="Carriers", text_auto=True, color="Mode", color_discrete_sequence=px.colors.qualitative.Prism)
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Transport Mode", "Carrier Count"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Diversify partners across Road, Rail, and Air to avoid bottlenecks.</div>', unsafe_allow_html=True)
        else:
            render_empty("Transport mode column not found.")

    with r1c2:
        st.markdown('<div class="q-box">❓ How are freight routes distributed across risk levels?</div>', unsafe_allow_html=True)
        if risk_col and not routes_df.empty:
            df_c = routes_df[risk_col].astype(str).value_counts().reset_index()
            df_c.columns = ["Risk", "Routes"]
            fig = px.pie(df_c, names="Risk", values="Routes", hole=0.45, color_discrete_sequence=["#EF4444", "#F59E0B", "#10B981", "#38BDF8"])
            st.plotly_chart(style_fig(fig), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Pre-assign backup carriers for High-risk corridors.</div>', unsafe_allow_html=True)
        else:
            render_empty("Risk level column not found.")

    r2c1, r2c2 = st.columns(2)
    with r2c1:
        st.markdown('<div class="q-box">❓ Which transport mode delivers the highest average SLA benchmark?</div>', unsafe_allow_html=True)
        if mode_col and score_col and not f_carriers.empty:
            tmp = f_carriers.copy()
            tmp[score_col] = pd.to_numeric(tmp[score_col], errors="coerce")
            df_c = tmp.groupby(mode_col)[score_col].mean().reset_index()
            fig = px.bar(df_c, x=mode_col, y=score_col, text_auto=".2f", color=score_col, color_continuous_scale="Blues")
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Transport Mode", "Avg SLA Benchmark"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Re-negotiate SLA terms with lowest-scoring transport modes.</div>', unsafe_allow_html=True)
        else:
            render_empty("Score/Mode column not found.")

    with r2c2:
        st.markdown('<div class="q-box">❓ What is the distance spread across our freight corridors?</div>', unsafe_allow_html=True)
        if dist_col and not routes_df.empty:
            tmp = pd.to_numeric(routes_df[dist_col], errors="coerce").dropna()
            fig = px.histogram(tmp, nbins=20, color_discrete_sequence=["#38BDF8"])
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Distance (km)", "Number of Routes"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Use hub-and-spoke relay transfers for long-haul outliers.</div>', unsafe_allow_html=True)
        else:
            render_empty("Distance column not found.")

    r3c1, r3c2 = st.columns(2)
    with r3c1:
        st.markdown('<div class="q-box">❓ How much average transit time is needed per distance band?</div>', unsafe_allow_html=True)
        if dist_col and hrs_col and not routes_df.empty:
            tmp = routes_df.copy()
            tmp[dist_col] = pd.to_numeric(tmp[dist_col], errors="coerce")
            tmp[hrs_col] = pd.to_numeric(tmp[hrs_col], errors="coerce")
            tmp = tmp.dropna(subset=[dist_col, hrs_col])
            tmp["Distance Band"] = pd.cut(
                tmp[dist_col],
                bins=[0, 500, 1000, 1500, 2000, 5000],
                labels=["0-500 km", "501-1000 km", "1001-1500 km", "1501-2000 km", "2000+ km"]
            )
            band_df = tmp.groupby("Distance Band", observed=False)[hrs_col].mean().reset_index()
            fig = px.bar(band_df, x="Distance Band", y=hrs_col, text_auto=".1f", color=hrs_col, color_continuous_scale="Tealgrn")
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Distance Band", "Avg Transit Hours"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Use these distance bands to set realistic customer delivery ETAs.</div>', unsafe_allow_html=True)
        else:
            render_empty("Distance/Hours columns not found.")

    with r3c2:
        st.markdown('<div class="q-box">❓ Which 10 longest freight lanes require extra SLA buffer time?</div>', unsafe_allow_html=True)
        if dist_col and not routes_df.empty:
            tmp = routes_df.copy()
            tmp[dist_col] = pd.to_numeric(tmp[dist_col], errors="coerce")
            st.dataframe(tmp.sort_values(by=dist_col, ascending=False).head(10), width="stretch", hide_index=True, height=320)
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Add buffer transit hours on these 10 extreme corridors.</div>', unsafe_allow_html=True)
        else:
            render_empty("Route data not found.")

# ==========================================
# PAGE 3: HUB DWELL & TELEMETRY
# ==========================================
elif page == "hub":
    st.markdown("## 🏭 Hub Dwell Time & Telemetry Diagnostics")
    dwell_col = get_col(f_telemetry, ["dwell_time_min", "dwell_time", "dwell_minutes", "dwell"])
    delay_col = get_col(f_telemetry, ["delay_reason", "delay_reason_code", "reason"])
    hub_id_col = get_col(f_telemetry, ["hub_id", "warehouse_id"])
    cap_col = get_col(hubs_df, ["pallet_capacity", "capacity"])

    t_dwell = pd.to_numeric(f_telemetry[dwell_col], errors="coerce") if dwell_col else pd.Series(dtype=float)
    avg_dwell = t_dwell.mean() if not t_dwell.empty else 0.0
    max_dwell = t_dwell.max() if not t_dwell.empty else 0.0
    med_dwell = t_dwell.median() if not t_dwell.empty else 0.0
    total_cap = pd.to_numeric(hubs_df[cap_col], errors="coerce").sum() if cap_col else 0.0

    k1, k2, k3, k4, k5, k6 = st.columns(6)
    kpi_card(k1, "📡", "Scan Events", f"{len(f_telemetry):,}", "#38BDF8")
    kpi_card(k2, "🏭", "Hubs", f"{len(hubs_df):,}", "#818CF8")
    kpi_card(k3, "⏱️", "Avg Dwell", f"{avg_dwell:.1f} min", "#FBBF24")
    kpi_card(k4, "📉", "Median Dwell", f"{med_dwell:.1f} min", "#34D399")
    kpi_card(k5, "🚨", "Max Dwell", f"{max_dwell:,.0f} min", "#EF4444")
    kpi_card(k6, "📦", "Pallet Cap.", f"{total_cap:,.0f}", "#F472B6")

    st.markdown("---")
    r1c1, r1c2 = st.columns(2)
    with r1c1:
        st.markdown('<div class="q-box">❓ Which warehouse hubs suffer the longest average dwell times?</div>', unsafe_allow_html=True)
        if dwell_col and hub_id_col and not f_telemetry.empty:
            tmp = f_telemetry.copy()
            tmp[dwell_col] = pd.to_numeric(tmp[dwell_col], errors="coerce")
            hd = tmp.groupby(hub_id_col)[dwell_col].mean().sort_values(ascending=False).head(10).reset_index()
            fig = px.bar(hd, x=dwell_col, y=hub_id_col, orientation="h", color=dwell_col, color_continuous_scale="Reds")
            fig.update_layout(yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(style_fig(fig, "Avg Dwell Time (min)", "Hub ID"), width="stretch")
            st.markdown(f'<div class="s-box">✅ <b>Solution:</b> Hub <b>{hd.iloc[0][hub_id_col]}</b> leads dwell time ({hd.iloc[0][dwell_col]:.1f} min) — add dock shifts.</div>', unsafe_allow_html=True)
        else:
            render_empty("Dwell time / hub_id column not found.")

    with r1c2:
        st.markdown('<div class="q-box">❓ What are the top root causes driving hub shipment delays?</div>', unsafe_allow_html=True)
        if delay_col and not f_telemetry.empty:
            dc = f_telemetry[delay_col].dropna().astype(str).value_counts().head(8).reset_index()
            dc.columns = ["Delay Reason", "Events"]
            fig = px.bar(dc, x="Delay Reason", y="Events", text_auto=True, color="Events", color_continuous_scale="Purp")
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Delay Reason", "Events"), width="stretch")
            st.markdown(f'<div class="s-box">✅ <b>Solution:</b> Fix <b>{dc.iloc[0]["Delay Reason"]}</b> first for the fastest SLA recovery.</div>', unsafe_allow_html=True)
        else:
            render_empty("Delay reason column not found.")

    r2c1, r2c2 = st.columns(2)
    with r2c1:
        st.markdown('<div class="q-box">❓ How wide is the dwell time distribution across scan checkpoints?</div>', unsafe_allow_html=True)
        if not t_dwell.empty:
            fig = px.histogram(t_dwell.dropna(), nbins=25, color_discrete_sequence=["#FBBF24"])
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Dwell Time (min)", "Scan Count"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Right-tail outliers indicate stuck parcels needing manual audit.</div>', unsafe_allow_html=True)
        else:
            render_empty("Dwell time column not found.")

    with r2c2:
        st.markdown('<div class="q-box">❓ What percentage share does each delay reason contribute?</div>', unsafe_allow_html=True)
        if delay_col and not f_telemetry.empty:
            dc = f_telemetry[delay_col].dropna().astype(str).value_counts().head(6).reset_index()
            dc.columns = ["Reason", "Count"]
            fig = px.pie(dc, names="Reason", values="Count", hole=0.5, color_discrete_sequence=px.colors.qualitative.Pastel)
            st.plotly_chart(style_fig(fig), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Eliminating the top 2 causes recovers most delayed shipments.</div>', unsafe_allow_html=True)
        else:
            render_empty("Delay reason column not found.")

    r3c1, r3c2 = st.columns(2)
    with r3c1:
        st.markdown('<div class="q-box">❓ Which 10 hubs hold the highest pallet storage capacity?</div>', unsafe_allow_html=True)
        h_name = get_col(hubs_df, ["hub_name", "hub_id", "city"])
        if cap_col and h_name and not hubs_df.empty:
            tmp = hubs_df.copy()
            tmp[cap_col] = pd.to_numeric(tmp[cap_col], errors="coerce")
            hc = tmp.sort_values(by=cap_col, ascending=False).head(10)
            fig = px.bar(hc, x=h_name, y=cap_col, text_auto=True, color=cap_col, color_continuous_scale="Teal")
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Hub", "Pallet Capacity"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Shift overflow stock from smaller hubs to high-capacity hubs.</div>', unsafe_allow_html=True)
        else:
            render_empty("Hub capacity column not found.")

    with r3c2:
        st.markdown('<div class="q-box">❓ Raw Telemetry Checkpoint Sample for SLA Verification</div>', unsafe_allow_html=True)
        if not f_telemetry.empty:
            st.dataframe(f_telemetry.head(50), width="stretch", height=320)
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Audit delayed scan records directly against dock logs.</div>', unsafe_allow_html=True)
        else:
            render_empty("Telemetry dataset not loaded.")

# ==========================================
# PAGE 4: BILLING, CLIENTS & CARGO
# ==========================================
elif page == "billing":
    st.markdown("## 💰 Client Billing, Fleet & Cargo Weight Analytics")
    inv_amt = get_col(f_invoices, ["total_amount", "invoice_total", "grand_total", "billed", "amount"])
    cat_col = get_col(f_parcels, ["cargo_category", "category"])
    act_wt = get_col(f_parcels, ["actual_weight_kg", "actual_weight"])
    vol_wt = get_col(f_parcels, ["volumetric_weight_kg", "volumetric_weight"])
    fuel_col = get_col(fleet_df, ["fuel_type", "fuel"])

    tot_inv = pd.to_numeric(f_invoices[inv_amt], errors="coerce").sum() if inv_amt else 0.0
    avg_inv = pd.to_numeric(f_invoices[inv_amt], errors="coerce").mean() if inv_amt else 0.0
    avg_act = pd.to_numeric(f_parcels[act_wt], errors="coerce").mean() if act_wt else 0.0
    avg_vol = pd.to_numeric(f_parcels[vol_wt], errors="coerce").mean() if vol_wt else 0.0

    k1, k2, k3, k4, k5, k6 = st.columns(6)
    kpi_card(k1, "🧾", "Invoices", f"{len(f_invoices):,}", "#38BDF8")
    kpi_card(k2, "💰", "Total Billed", f"₹{tot_inv/1e7:,.2f} Cr" if tot_inv >= 1e7 else f"₹{tot_inv:,.0f}", "#34D399")
    kpi_card(k3, "💳", "Avg Invoice", f"₹{avg_inv:,.0f}", "#818CF8")
    kpi_card(k4, "📬", "Parcels", f"{len(f_parcels):,}", "#FBBF24")
    kpi_card(k5, "⚖️", "Avg Actual Wt", f"{avg_act:.2f} kg", "#38BDF8")
    kpi_card(k6, "📐", "Avg Vol. Wt", f"{avg_vol:.2f} kg", "#F472B6")

    st.markdown("---")
    r1c1, r1c2 = st.columns(2)
    with r1c1:
        st.markdown('<div class="q-box">❓ How much freight revenue is Paid vs Pending / Overdue?</div>', unsafe_allow_html=True)
        if pay_col and inv_amt and not f_invoices.empty:
            tmp = f_invoices.copy()
            tmp[inv_amt] = pd.to_numeric(tmp[inv_amt], errors="coerce")
            pd_df = tmp.groupby(pay_col)[inv_amt].sum().reset_index()
            fig = px.bar(pd_df, x=pay_col, y=inv_amt, text_auto=".2s", color=pay_col, color_discrete_sequence=["#34D399", "#FBBF24", "#EF4444", "#38BDF8"])
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Payment Status", "Total Revenue (₹)"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Automate payment reminders for Overdue/Pending accounts.</div>', unsafe_allow_html=True)
        else:
            render_empty("Payment status / amount column not found.")

    with r1c2:
        st.markdown('<div class="q-box">❓ How does Actual Weight compare against Volumetric Weight?</div>', unsafe_allow_html=True)
        if cat_col and act_wt and vol_wt and not f_parcels.empty:
            tmp = f_parcels.copy()
            tmp[act_wt] = pd.to_numeric(tmp[act_wt], errors="coerce")
            tmp[vol_wt] = pd.to_numeric(tmp[vol_wt], errors="coerce")
            wt = tmp.groupby(cat_col)[[act_wt, vol_wt]].mean().reset_index()
            fig = px.bar(wt, x=cat_col, y=[act_wt, vol_wt], barmode="group", color_discrete_sequence=["#38BDF8", "#818CF8"])
            st.plotly_chart(style_fig(fig, "Cargo Category", "Avg Weight (kg)"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Bill on <b>MAX(Actual, Volumetric)</b> to eliminate revenue leakage.</div>', unsafe_allow_html=True)
        else:
            render_empty("Parcel weight/category columns not found.")

    r2c1, r2c2 = st.columns(2)
    with r2c1:
        st.markdown('<div class="q-box">❓ What is the invoice count share by payment status?</div>', unsafe_allow_html=True)
        if pay_col and not f_invoices.empty:
            pc = f_invoices[pay_col].astype(str).value_counts().reset_index()
            pc.columns = ["Status", "Count"]
            fig = px.pie(pc, names="Status", values="Count", hole=0.5, color_discrete_sequence=["#10B981", "#F59E0B", "#EF4444", "#38BDF8"])
            st.plotly_chart(style_fig(fig), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Track overdue count ratio weekly in finance reviews.</div>', unsafe_allow_html=True)
        else:
            render_empty("Payment status column not found.")

    with r2c2:
        st.markdown('<div class="q-box">❓ Which cargo categories account for the highest parcel volume?</div>', unsafe_allow_html=True)
        if cat_col and not f_parcels.empty:
            cc = f_parcels[cat_col].astype(str).value_counts().head(10).reset_index()
            cc.columns = ["Category", "Parcels"]
            fig = px.bar(cc, x="Category", y="Parcels", text_auto=True, color="Parcels", color_continuous_scale="Tealgrn")
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Cargo Category", "Parcels"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Standardize box dimensions for top cargo categories.</div>', unsafe_allow_html=True)
        else:
            render_empty("Cargo category column not found.")

    r3c1, r3c2 = st.columns(2)
    with r3c1:
        st.markdown('<div class="q-box">❓ What share of our fleet runs on green fuels (EV / CNG)?</div>', unsafe_allow_html=True)
        if fuel_col and not fleet_df.empty:
            fd = fleet_df[fuel_col].astype(str).value_counts().reset_index()
            fd.columns = ["Fuel Type", "Vehicles"]
            fig = px.pie(fd, names="Fuel Type", values="Vehicles", hole=0.45, color_discrete_sequence=["#10B981", "#38BDF8", "#64748B", "#F59E0B"])
            st.plotly_chart(style_fig(fig), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Shift short-haul urban hub loops to EV/CNG vehicles.</div>', unsafe_allow_html=True)
        else:
            render_empty("Fuel type column not found.")

    with r3c2:
        st.markdown('<div class="q-box">❓ How are freight invoice amounts distributed across orders?</div>', unsafe_allow_html=True)
        if inv_amt and not f_invoices.empty:
            amt_s = pd.to_numeric(f_invoices[inv_amt], errors="coerce").dropna()
            fig = px.histogram(amt_s, nbins=25, color_discrete_sequence=["#818CF8"])
            fig.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig, "Invoice Amount (₹)", "Invoices"), width="stretch")
            st.markdown('<div class="s-box">✅ <b>Solution:</b> Audit extreme high-value invoices for formula errors.</div>', unsafe_allow_html=True)
        else:
            render_empty("Invoice amount column not found.")
