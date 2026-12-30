import hashlib
import json
import os
from datetime import date, datetime, timedelta
from urllib.parse import quote

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ---------------------------------------------------------
# 1. CẤU HÌNH TRANG & GIAO DIỆN DARK FINTECH + HIỆU ỨNG MƯỢT
# ---------------------------------------------------------
st.set_page_config(
    page_title="FinTech Pro | Nền tảng Công nghệ Tài chính Toàn diện",
    page_icon="💎",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    .stApp {
        background: radial-gradient(circle at 12% 15%, rgba(56, 189, 248, 0.09) 0%, transparent 40%),
                    radial-gradient(circle at 88% 85%, rgba(99, 102, 241, 0.09) 0%, transparent 40%),
                    linear-gradient(135deg, #070b14 0%, #0d1322 50%, #090e1a 100%) !important;
        color: #f1f5f9 !important;
        font-family: 'Inter', sans-serif !important;
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    section[data-testid="stSidebar"] {
        background: rgba(11, 17, 32, 0.92) !important;
        border-right: 1px solid rgba(148, 163, 184, 0.12) !important;
        backdrop-filter: blur(14px);
    }
    section[data-testid="stSidebar"] * {
        color: #e2e8f0 !important;
    }

    div[data-testid="stRadio"] > div[role="radiogroup"] > label {
        background: rgba(30, 41, 59, 0.35);
        border: 1px solid rgba(148, 163, 184, 0.12);
        border-radius: 12px;
        padding: 10px 13px;
        margin-bottom: 7px;
        transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
        cursor: pointer;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] > label:hover {
        background: rgba(56, 189, 248, 0.14);
        border-color: rgba(56, 189, 248, 0.5);
        transform: translateX(5px);
    }

    @keyframes fadeSlideUpA {
        0% { opacity: 0; transform: translateY(20px) scale(0.992); filter: blur(2px); }
        100% { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
    }
    @keyframes fadeSlideUpB {
        0% { opacity: 0; transform: translateY(20px) scale(0.992); filter: blur(2px); }
        100% { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
    }

    .page-transition-a { animation: fadeSlideUpA 0.52s cubic-bezier(0.16, 1, 0.3, 1) both; }
    .page-transition-b { animation: fadeSlideUpB 0.52s cubic-bezier(0.16, 1, 0.3, 1) both; }

    .block-container {
        padding-top: 2.1rem !important;
        padding-bottom: 3rem !important;
        max-width: 1300px;
    }

    .fintech-title {
        font-size: 2.15rem;
        font-weight: 800;
        background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0px;
        letter-spacing: -0.5px;
    }
    .fintech-subtitle {
        color: #94a3b8 !important;
        font-size: 0.95rem;
        margin-top: 4px;
        margin-bottom: 22px;
    }

    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, rgba(22, 33, 56, 0.85), rgba(15, 23, 42, 0.92)) !important;
        border: 1px solid rgba(148, 163, 184, 0.16) !important;
        padding: 18px 20px !important;
        border-radius: 16px !important;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35) !important;
        transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1) !important;
        backdrop-filter: blur(10px);
    }
    div[data-testid="stMetric"]:hover {
        transform: translateY(-4px);
        border-color: rgba(56, 189, 248, 0.65) !important;
        box-shadow: 0 12px 30px rgba(56, 189, 248, 0.16) !important;
    }
    div[data-testid="stMetricLabel"] p,
    div[data-testid="stMetricLabel"] label {
        color: #94a3b8 !important;
        font-size: 0.88rem !important;
        font-weight: 500 !important;
    }
    div[data-testid="stMetricValue"] div {
        color: #f8fafc !important;
        font-size: 1.55rem !important;
        font-weight: 700 !important;
    }

    .glass-card {
        background: rgba(15, 23, 42, 0.68);
        border: 1px solid rgba(148, 163, 184, 0.14);
        border-radius: 16px;
        padding: 18px 20px;
        margin-bottom: 16px;
        backdrop-filter: blur(10px);
        box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25);
    }
    .card-label {
        font-size: 1.02rem;
        font-weight: 700;
        color: #f8fafc;
        margin-bottom: 8px;
    }
    .block-card {
        background: rgba(15, 23, 42, 0.85);
        border: 1px solid rgba(56, 189, 248, 0.3);
        border-left: 4px solid #38bdf8;
        border-radius: 12px;
        padding: 14px 16px;
        margin-bottom: 12px;
        font-size: 0.86rem;
    }
    .block-card-bad {
        background: rgba(69, 10, 10, 0.45);
        border: 1px solid rgba(244, 63, 94, 0.6);
        border-left: 4px solid #f43f5e;
        border-radius: 12px;
        padding: 14px 16px;
        margin-bottom: 12px;
        font-size: 0.86rem;
    }
    .hash-text {
        font-family: monospace;
        color: #7dd3fc;
        font-size: 0.78rem;
        word-break: break-all;
    }

    h1, h2, h3, h4, p, span, label { color: #f1f5f9; }

    div[data-testid="stExpander"],
    div[data-testid="stForm"] {
        background: rgba(15, 23, 42, 0.68) !important;
        border: 1px solid rgba(148, 163, 184, 0.16) !important;
        border-radius: 16px !important;
    }

    button[kind="primary"] {
        background: linear-gradient(90deg, #0284c7, #4f46e5) !important;
        border: none !important;
        border-radius: 10px !important;
        color: white !important;
        font-weight: 600 !important;
        transition: all 0.25s ease !important;
    }
    button[kind="primary"]:hover {
        opacity: 0.92;
        transform: scale(1.02);
        box-shadow: 0 0 18px rgba(56, 189, 248, 0.45);
    }

    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #38bdf8, #818cf8) !important;
    }

    .brand-logo {
        font-size: 1.55rem;
        font-weight: 800;
        background: linear-gradient(90deg, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 2px;
    }
    .brand-tag {
        color: #94a3b8 !important;
        font-size: 0.80rem;
        margin-bottom: 14px;
    }

    .user-badge {
        position: fixed;
        top: 14px;
        right: 115px;
        z-index: 999999;
        background: rgba(15, 23, 42, 0.9);
        border: 1px solid rgba(56, 189, 248, 0.45);
        border-radius: 999px;
        padding: 6px 15px;
        display: flex;
        align-items: center;
        gap: 8px;
        font-family: 'Inter', sans-serif;
        font-size: 0.83rem;
        font-weight: 600;
        color: #f1f5f9;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.35);
        transition: all 0.25s ease;
    }
    .user-badge:hover {
        border-color: rgba(56, 189, 248, 0.95);
        box-shadow: 0 0 14px rgba(56, 189, 248, 0.3);
        transform: translateY(-1px);
    }
    .user-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: #10b981;
        box-shadow: 0 0 8px #10b981;
    }
</style>
<div class="user-badge">
    <span class="user-dot"></span>
    <span>Nguyễn Công Tuấn</span>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# 2. KẾT NỐI SUPABASE (TỰ ĐỘNG CHUYỂN DEMO NẾU CHƯA CÓ KEY)
# ---------------------------------------------------------
@st.cache_resource
def init_supabase():
    url = os.getenv("SUPABASE_URL", "")
    key = os.getenv("SUPABASE_KEY", "")
    if not url and hasattr(st, "secrets"):
        try:
            url = st.secrets.get("SUPABASE_URL", "")
            key = st.secrets.get("SUPABASE_KEY", "")
        except Exception:
            pass
    if url and key and "your-project-id" not in url:
        try:
            from supabase import create_client
            return create_client(url, key), True
        except Exception:
            return None, False
    return None, False

supabase, is_connected = init_supabase()

def get_demo_data():
    today = date.today()
    return [
        {"id": 1, "tx_date": str(today - timedelta(days=1)), "tx_type": "Thu nhập", "category": "Lương", "amount": 32000000, "note": "Lương tháng hiện tại"},
        {"id": 2, "tx_date": str(today - timedelta(days=2)), "tx_type": "Chi tiêu", "category": "Nhà cửa & Điện nước", "amount": 7500000, "note": "Thuê căn hộ"},
        {"id": 3, "tx_date": str(today - timedelta(days=3)), "tx_type": "Chi tiêu", "category": "Ăn uống", "amount": 4200000, "note": "Siêu thị & ăn ngoài"},
        {"id": 4, "tx_date": str(today - timedelta(days=5)), "tx_type": "Thu nhập", "category": "Đầu tư / Cổ tức", "amount": 5500000, "note": "Lãi chứng chỉ quỹ"},
        {"id": 5, "tx_date": str(today - timedelta(days=6)), "tx_type": "Chi tiêu", "category": "Di chuyển", "amount": 1800000, "note": "Xăng xe & Grab"},
        {"id": 6, "tx_date": str(today - timedelta(days=8)), "tx_type": "Chi tiêu", "category": "Giải trí & Mua sắm", "amount": 3500000, "note": "Mua đồ cá nhân"},
        {"id": 7, "tx_date": str(today - timedelta(days=12)), "tx_type": "Thu nhập", "category": "Freelance", "amount": 8000000, "note": "Dự án thiết kế ngoài"},
    ]

def load_transactions():
    if is_connected:
        res = supabase.table("transactions").select("*").order("tx_date", desc=True).execute()
        df = pd.DataFrame(res.data)
    else:
        if "demo_tx" not in st.session_state:
            st.session_state.demo_tx = get_demo_data()
        df = pd.DataFrame(st.session_state.demo_tx)
    if not df.empty:
        df["tx_date"] = pd.to_datetime(df["tx_date"])
        df["amount"] = pd.to_numeric(df["amount"])
    return df

def add_transaction(tx_date, tx_type, category, amount, note):
    payload = {
        "tx_date": str(tx_date),
        "tx_type": tx_type,
        "category": category,
        "amount": float(amount),
        "note": note,
    }
    if is_connected:
        supabase.table("transactions").insert(payload).execute()
    else:
        new_id = max([x["id"] for x in st.session_state.demo_tx], default=0) + 1
        payload["id"] = new_id
        st.session_state.demo_tx.insert(0, payload)

def delete_transaction(tx_id):
    if is_connected:
        supabase.table("transactions").delete().eq("id", tx_id).execute()
    else:
        st.session_state.demo_tx = [x for x in st.session_state.demo_tx if x["id"] != tx_id]

def fmt_vnd(val):
    return f"{val:,.0f} đ".replace(",", ".")

# ---------------------------------------------------------
# 3. HÀM HỖ TRỢ BLOCKCHAIN (SHA-256)
# ---------------------------------------------------------
def compute_hash(index, timestamp, data, previous_hash):
    block_string = json.dumps(
        {"index": index, "timestamp": timestamp, "data": data, "previous_hash": previous_hash},
        sort_keys=True,
        ensure_ascii=False,
    )
    return hashlib.sha256(block_string.encode("utf-8")).hexdigest()

def build_blockchain(df):
    chain = []
    # Genesis Block
    genesis_ts = "2026-01-01 00:00:00"
    genesis_data = {"tx_type": "GENESIS", "category": "Khởi tạo chuỗi", "amount": 0, "note": "Khối gốc FinTech Pro"}
    genesis_hash = compute_hash(0, genesis_ts, genesis_data, "0" * 64)
    chain.append({
        "index": 0,
        "timestamp": genesis_ts,
        "data": genesis_data,
        "previous_hash": "0" * 64,
        "hash": genesis_hash,
    })

    if not df.empty:
        sorted_df = df.sort_values("tx_date", ascending=True).reset_index(drop=True)
        for i, row in sorted_df.iterrows():
            idx = i + 1
            ts = row["tx_date"].strftime("%Y-%m-%d")
            data = {
                "id": int(row["id"]),
                "tx_type": str(row["tx_type"]),
                "category": str(row["category"]),
                "amount": float(row["amount"]),
                "note": str(row["note"]),
            }
            prev_hash = chain[-1]["hash"]
            curr_hash = compute_hash(idx, ts, data, prev_hash)
            chain.append({
                "index": idx,
                "timestamp": ts,
                "data": data,
                "previous_hash": prev_hash,
                "hash": curr_hash,
            })
    return chain

def verify_chain(chain):
    for i in range(1, len(chain)):
        curr = chain[i]
        prev = chain[i - 1]
        recalculated = compute_hash(curr["index"], curr["timestamp"], curr["data"], curr["previous_hash"])
        if curr["hash"] != recalculated or curr["previous_hash"] != prev["hash"]:
            return False, i
    return True, None

# ---------------------------------------------------------
# 4. THANH ĐIỀU HƯỚNG (SIDEBAR)
# ---------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="brand-logo">💎 FinTech Pro</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand-tag">Thanh toán • Cho vay • AI • Blockchain</div>', unsafe_allow_html=True)
    st.divider()

    menu = st.radio(
        "ĐIỀU HƯỚNG",
        [
            "📊 Tổng quan (Dashboard)",
            "💸 Sổ giao dịch (Supabase)",
            "📱 Thanh toán (VietQR)",
            "🎯 Ngân sách & Mục tiêu",
            "🤖 Cho vay & Máy học (AI/ML)",
            "⛓️ Blockchain (Sổ cái)",
        ],
    )

    st.divider()
    if is_connected:
        st.success("🟢 Đã kết nối Supabase")
    else:
        st.info("🟡 Chế độ Demo\n\nĐiền `SUPABASE_URL` & `SUPABASE_KEY` vào file `.env` để lưu dữ liệu thật.")

# ---------------------------------------------------------
# 5. KÍCH HOẠT HIỆU ỨNG CHUYỂN MỤC MỖI KHI ĐỔI MENU
# ---------------------------------------------------------
if "last_menu" not in st.session_state:
    st.session_state.last_menu = menu
    st.session_state.anim_toggle = False
elif st.session_state.last_menu != menu:
    st.session_state.last_menu = menu
    st.session_state.anim_toggle = not st.session_state.anim_toggle

anim_class = "page-transition-a" if st.session_state.anim_toggle else "page-transition-b"
st.markdown(f'<div class="{anim_class}">', unsafe_allow_html=True)

df = load_transactions()

# -------- TRANG 1: TỔNG QUAN --------
if menu == "📊 Tổng quan (Dashboard)":
    st.markdown('<div class="fintech-title">Tổng quan Tài chính</div>', unsafe_allow_html=True)
    st.markdown('<div class="fintech-subtitle">Theo dõi dòng tiền, cơ cấu chi tiêu và hiệu suất tiết kiệm theo thời gian thực.</div>', unsafe_allow_html=True)

    total_income = df[df["tx_type"] == "Thu nhập"]["amount"].sum() if not df.empty else 0
    total_expense = df[df["tx_type"] == "Chi tiêu"]["amount"].sum() if not df.empty else 0
    net_balance = total_income - total_expense
    saving_rate = (net_balance / total_income * 100) if total_income > 0 else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Số dư ròng", fmt_vnd(net_balance), f"{saving_rate:.1f}% tỷ lệ giữ lại")
    col2.metric("Tổng thu nhập", fmt_vnd(total_income))
    col3.metric("Tổng chi tiêu", fmt_vnd(total_expense))
    col4.metric("Số giao dịch", f"{len(df)} lệnh")

    st.write("")
    if not df.empty:
        c1, c2 = st.columns([3, 2], gap="medium")
        with c1:
            st.markdown('<div class="glass-card"><div class="card-label">Biểu đồ Dòng tiền (Thu vs Chi)</div>', unsafe_allow_html=True)
            daily = df.groupby(["tx_date", "tx_type"])["amount"].sum().reset_index()
            fig_bar = px.bar(
                daily, x="tx_date", y="amount", color="tx_type", barmode="group",
                color_discrete_map={"Thu nhập": "#10b981", "Chi tiêu": "#f43f5e"},
                labels={"tx_date": "Ngày", "amount": "Số tiền (VNĐ)", "tx_type": "Loại"},
                template="plotly_dark",
            )
            fig_bar.update_layout(
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", height=320,
                margin=dict(l=10, r=10, t=20, b=10), font=dict(color="#e2e8f0"),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                xaxis=dict(gridcolor="rgba(148,163,184,0.1)"),
                yaxis=dict(gridcolor="rgba(148,163,184,0.1)"),
            )
            st.plotly_chart(fig_bar, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)

        with c2:
            st.markdown('<div class="glass-card"><div class="card-label">Cơ cấu Chi tiêu</div>', unsafe_allow_html=True)
            exp_df = df[df["tx_type"] == "Chi tiêu"]
            if not exp_df.empty:
                fig_pie = px.pie(
                    exp_df, values="amount", names="category", hole=0.6,
                    color_discrete_sequence=["#38bdf8", "#818cf8", "#c084fc", "#f43f5e", "#10b981"],
                    template="plotly_dark",
                )
                fig_pie.update_layout(
                    plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", height=320,
                    margin=dict(l=10, r=10, t=20, b=10), font=dict(color="#e2e8f0"),
                )
                st.plotly_chart(fig_pie, use_container_width=True)
            else:
                st.info("Chưa có dữ liệu chi tiêu.")
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="glass-card"><div class="card-label">Giao dịch gần đây</div>', unsafe_allow_html=True)
        recent = df.head(5).copy()
        recent["tx_date"] = recent["tx_date"].dt.strftime("%d/%m/%Y")
        recent["amount"] = recent["amount"].apply(fmt_vnd)
        st.dataframe(recent[["tx_date", "tx_type", "category", "amount", "note"]], use_container_width=True, hide_index=True)
        st.markdown('</div>', unsafe_allow_html=True)

# -------- TRANG 2: SỔ GIAO DỊCH --------
elif menu == "💸 Sổ giao dịch (Supabase)":
    st.markdown('<div class="fintech-title">Quản lý Giao dịch</div>', unsafe_allow_html=True)
    st.markdown('<div class="fintech-subtitle">Thêm mới, lọc và xóa các khoản thu chi. Dữ liệu đồng bộ trực tiếp với Supabase.</div>', unsafe_allow_html=True)

    left_col, right_col = st.columns([1.15, 2], gap="large")
    with left_col:
        st.markdown('<div class="card-label">➕ Thêm giao dịch mới</div>', unsafe_allow_html=True)
        with st.form("tx_form", clear_on_submit=True):
            tx_date = st.date_input("Ngày giao dịch", value=date.today())
            tx_type = st.selectbox("Loại giao dịch", ["Chi tiêu", "Thu nhập"])
            categories = (
                ["Ăn uống", "Nhà cửa & Điện nước", "Di chuyển", "Giải trí & Mua sắm", "Sức khỏe", "Khác"]
                if tx_type == "Chi tiêu"
                else ["Lương", "Đầu tư / Cổ tức", "Freelance", "Thưởng", "Khác"]
            )
            category = st.selectbox("Danh mục", categories)
            amount = st.number_input("Số tiền (VNĐ)", min_value=1000, step=50000, value=100000)
            note = st.text_input("Ghi chú", placeholder="Ví dụ: Tiền ăn trưa, trả tiền điện...")

            if st.form_submit_button("Lưu giao dịch", type="primary", use_container_width=True):
                add_transaction(tx_date, tx_type, category, amount, note)
                st.success("Đã lưu giao dịch thành công!")
                st.rerun()

    with right_col:
        st.markdown('<div class="card-label">Lịch sử giao dịch chi tiết</div>', unsafe_allow_html=True)
        if not df.empty:
            filter_type = st.selectbox("Lọc theo loại", ["Tất cả", "Thu nhập", "Chi tiêu"])
            filtered_df = df if filter_type == "Tất cả" else df[df["tx_type"] == filter_type]

            display_df = filtered_df.copy()
            display_df["tx_date"] = display_df["tx_date"].dt.strftime("%d/%m/%Y")
            display_df["amount"] = display_df["amount"].apply(fmt_vnd)
            st.dataframe(display_df[["id", "tx_date", "tx_type", "category", "amount", "note"]], use_container_width=True, hide_index=True, height=310)

            d1, d2 = st.columns([2, 1])
            del_id = d1.number_input("Nhập ID giao dịch muốn xóa", min_value=1, step=1, label_visibility="collapsed")
            if d2.button("🗑️ Xóa giao dịch", use_container_width=True):
                delete_transaction(int(del_id))
                st.success(f"Đã xóa giao dịch ID #{int(del_id)}")
                st.rerun()
        else:
            st.info("Chưa có giao dịch nào.")

# -------- TRANG 3: THANH TOÁN (VIETQR) --------
elif menu == "📱 Thanh toán (VietQR)":
    st.markdown('<div class="fintech-title">Cổng Thanh toán & VietQR</div>', unsafe_allow_html=True)
    st.markdown('<div class="fintech-subtitle">Tạo mã QR chuyển khoản tức thì và tự động hạch toán giao dịch vào hệ thống.</div>', unsafe_allow_html=True)

    p1, p2 = st.columns([1.2, 1], gap="large")
    with p1:
        st.markdown('<div class="glass-card"><div class="card-label">Thông tin lệnh chuyển tiền</div>', unsafe_allow_html=True)
        bank_map = {
            "MB Bank (MB)": "MB",
            "Vietcombank (VCB)": "VCB",
            "Techcombank (TCB)": "TCB",
            "ACB": "ACB",
            "BIDV": "BIDV",
            "TPBank": "TPB",
        }
        bank_name = st.selectbox("Ngân hàng thụ hưởng", list(bank_map.keys()))
        account_no = st.text_input("Số tài khoản", value="0987654321")
        account_name = st.text_input("Tên người nhận", value="NGUYEN CONG TUAN")
        pay_amount = st.number_input("Số tiền thanh toán (VNĐ)", min_value=1000, step=50000, value=250000)
        pay_cat = st.selectbox("Hạng mục chi tiêu", ["Ăn uống", "Giải trí & Mua sắm", "Di chuyển", "Nhà cửa & Điện nước", "Khác"])
        pay_note = st.text_input("Nội dung chuyển khoản", value="Thanh toan FinTech Pro")

        if st.button("✅ Xác nhận đã thanh toán (Ghi sổ tự động)", type="primary", use_container_width=True):
            add_transaction(date.today(), "Chi tiêu", pay_cat, pay_amount, f"VietQR → {account_name} ({pay_note})")
            st.success(f"Đã ghi nhận lệnh thanh toán {fmt_vnd(pay_amount)} vào Sổ giao dịch!")
            st.balloons()
        st.markdown('</div>', unsafe_allow_html=True)

    with p2:
        st.markdown('<div class="glass-card" style="text-align:center;"><div class="card-label">Mã QR thanh toán động</div>', unsafe_allow_html=True)
        bank_code = bank_map[bank_name]
        qr_url = f"https://img.vietqr.io/image/{bank_code}-{account_no}-compact2.png?amount={int(pay_amount)}&addInfo={quote(pay_note)}&accountName={quote(account_name)}"
        st.image(qr_url, width=280, caption=f"{bank_name} • {account_no} • {fmt_vnd(pay_amount)}")
        st.caption("Mở ứng dụng ngân hàng bất kỳ để quét mã mô phỏng thanh toán.")
        st.markdown('</div>', unsafe_allow_html=True)

# -------- TRANG 4: NGÂN SÁCH & MỤC TIÊU --------
elif menu == "🎯 Ngân sách & Mục tiêu":
    st.markdown('<div class="fintech-title">Ngân sách & Mục tiêu</div>', unsafe_allow_html=True)
    st.markdown('<div class="fintech-subtitle">Kiểm soát hạn mức chi tiêu theo từng danh mục để tối ưu tài chính.</div>', unsafe_allow_html=True)

    budgets = {
        "Nhà cửa & Điện nước": 8000000,
        "Ăn uống": 6000000,
        "Di chuyển": 2500000,
        "Giải trí & Mua sắm": 3000000,
    }
    exp_by_cat = df[df["tx_type"] == "Chi tiêu"].groupby("category")["amount"].sum().to_dict() if not df.empty else {}

    cols = st.columns(2, gap="medium")
    for idx, (cat, limit) in enumerate(budgets.items()):
        spent = exp_by_cat.get(cat, 0)
        ratio = min(spent / limit, 1.0)
        percent = spent / limit * 100
        with cols[idx % 2]:
            st.markdown(f'<div class="glass-card"><div class="card-label">{cat}</div>', unsafe_allow_html=True)
            st.write(f"Đã chi: **{fmt_vnd(spent)}** / Hạn mức: `{fmt_vnd(limit)}` ({percent:.0f}%)")
            st.progress(ratio)
            if spent > limit:
                st.error(f"Vượt ngân sách {fmt_vnd(spent - limit)}!")
            else:
                st.caption(f"Còn lại: {fmt_vnd(limit - spent)}")
            st.markdown('</div>', unsafe_allow_html=True)

# -------- TRANG 5: CHO VAY & MÁY HỌC (AI/ML) --------
elif menu == "🤖 Cho vay & Máy học (AI/ML)":
    st.markdown('<div class="fintech-title">Cho vay & Máy học (AI/ML)</div>', unsafe_allow_html=True)
    st.markdown('<div class="fintech-subtitle">Chấm điểm tín dụng tự động, dự báo chi tiêu bằng hồi quy tuyến tính và mô phỏng khoản vay.</div>', unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["🤖 Chấm điểm Tín dụng (AI)", "📉 Dự báo Chi tiêu (ML)", "🏦 Tính Vay & Lãi kép"])

    with tab1:
        a1, a2 = st.columns([1.2, 1], gap="large")
        with a1:
            st.markdown('<div class="glass-card"><div class="card-label">Hồ sơ khách hàng vay</div>', unsafe_allow_html=True)
            income = st.number_input("Thu nhập hàng tháng (VNĐ)", value=25000000, step=1000000)
            debt = st.number_input("Tổng nợ trả góp hiện tại / tháng (VNĐ)", value=5000000, step=500000)
            loan_req = st.number_input("Số tiền muốn vay (VNĐ)", value=200000000, step=10000000)
            history_years = st.slider("Thâm niên lịch sử tín dụng (năm)", 0, 15, 4)
            late_pay = st.slider("Số lần trễ hạn trong 12 tháng qua", 0, 5, 0)
            st.markdown('</div>', unsafe_allow_html=True)

        # Mô hình chấm điểm xác suất trả nợ (Logistic formula)
        dti = debt / max(income, 1)  # Debt-to-Income ratio
        z = 1.8 - 4.2 * dti + 0.28 * history_years - 1.35 * late_pay + (income / 50000000) * 1.1
        prob_approve = 1 / (1 + np.exp(-z))
        credit_score = int(300 + prob_approve * 550)

        with a2:
            st.markdown('<div class="glass-card"><div class="card-label">Kết quả Đánh giá AI</div>', unsafe_allow_html=True)
            st.metric("Điểm tín dụng AI (300 - 850)", f"{credit_score} điểm", f"Xác suất duyệt: {prob_approve*100:.1f}%")
            st.metric("Tỷ lệ Nợ / Thu nhập (DTI)", f"{dti*100:.1f}%")

            if credit_score >= 680:
                st.success("✅ **PHÊ DUYỆT TỰ ĐỘNG (Hạng A)**\n\nĐề xuất lãi suất ưu đãi: **7.9%/năm**")
                max_limit = income * 15
            elif credit_score >= 560:
                st.warning("⚠️ **DUYỆT CÓ ĐIỀU KIỆN (Hạng B)**\n\nĐề xuất lãi suất: **10.5%/năm** (Cần bổ sung sao kê)")
                max_limit = income * 8
            else:
                st.error("❌ **TỪ CHỐI (Rủi ro cao)**\n\nKhuyến nghị giảm tỷ lệ DTI và cải thiện lịch sử trả nợ.")
                max_limit = 0

            st.caption(f"Hạn mức vay tối đa đề xuất: **{fmt_vnd(max_limit)}**")
            if loan_req > max_limit and max_limit > 0:
                st.info(f"Khoản vay yêu cầu vượt hạn mức đề xuất {fmt_vnd(loan_req - max_limit)}.")
            st.markdown('</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<div class="glass-card"><div class="card-label">Dự báo Chi tiêu bằng Hồi quy Tuyến tính (Linear Regression)</div>', unsafe_allow_html=True)
        # Dữ liệu chi tiêu 6 tháng mẫu + tháng hiện tại
        current_exp = df[df["tx_type"] == "Chi tiêu"]["amount"].sum() if not df.empty else 17000000
        months_idx = np.array([1, 2, 3, 4, 5, 6])
        hist_exp = np.array([14.2, 15.1, 14.8, 16.0, 16.4, max(current_exp / 1e6, 5.0)])

        # Fit đường hồi quy tuyến tính y = ax + b bằng NumPy
        slope, intercept = np.polyfit(months_idx, hist_exp, 1)
        next_months = np.array([7, 8, 9])
        pred_exp = slope * next_months + intercept

        m1, m2, m3 = st.columns(3)
        m1.metric("Dự báo Tháng 7", fmt_vnd(pred_exp[0] * 1e6), f"{slope:+.2f} tr/tháng")
        m2.metric("Dự báo Tháng 8", fmt_vnd(pred_exp[1] * 1e6))
        m3.metric("Dự báo Tháng 9", fmt_vnd(pred_exp[2] * 1e6))

        fig_ml = go.Figure()
        fig_ml.add_trace(go.Scatter(x=[f"T{i}" for i in months_idx], y=hist_exp * 1e6, mode="lines+markers", name="Chi tiêu thực tế", line=dict(color="#38bdf8", width=3)))
        fig_ml.add_trace(go.Scatter(x=[f"T{i}" for i in next_months], y=pred_exp * 1e6, mode="lines+markers", name="Dự báo ML", line=dict(color="#c084fc", width=3, dash="dash")))
        fig_ml.update_layout(
            template="plotly_dark", plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)",
            height=320, font=dict(color="#e2e8f0"),
            xaxis=dict(gridcolor="rgba(148,163,184,0.1)"), yaxis=dict(gridcolor="rgba(148,163,184,0.1)"),
        )
        st.plotly_chart(fig_ml, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with tab3:
        c1, c2 = st.columns(2, gap="large")
        with c1:
            st.markdown('<div class="glass-card"><div class="card-label">📈 Tính Lãi Kép (Đầu tư)</div>', unsafe_allow_html=True)
            principal = st.number_input("Vốn ban đầu (VNĐ)", value=50000000, step=5000000)
            monthly = st.number_input("Góp thêm mỗi tháng (VNĐ)", value=5000000, step=500000)
            rate = st.slider("Lãi suất kỳ vọng (%/năm)", 1.0, 25.0, 10.0, 0.5)
            years = st.slider("Thời gian đầu tư (năm)", 1, 40, 10)
            months = years * 12
            r = rate / 100 / 12
            bal = principal
            for _ in range(months):
                bal = bal * (1 + r) + monthly
            st.metric("Tổng tài sản dự kiến", fmt_vnd(bal), f"Lãi ròng: +{fmt_vnd(bal - (principal + monthly * months))}")
            st.markdown('</div>', unsafe_allow_html=True)

        with c2:
            st.markdown('<div class="glass-card"><div class="card-label">🏦 Tính Trả Nợ Vay (EMI)</div>', unsafe_allow_html=True)
            loan = st.number_input("Số tiền vay (VNĐ)", value=500000000, step=10000000)
            loan_rate = st.slider("Lãi suất vay (%/năm)", 3.0, 20.0, 8.5, 0.5)
            loan_years = st.slider("Thời hạn vay (năm)", 1, 30, 10)
            n = loan_years * 12
            lr = loan_rate / 100 / 12
            emi = loan * (lr * (1 + lr) ** n) / ((1 + lr) ** n - 1)
            st.metric("Trả hàng tháng (cố định)", fmt_vnd(emi), f"Tổng lãi: {fmt_vnd(emi * n - loan)}")
            st.markdown('</div>', unsafe_allow_html=True)

# -------- TRANG 6: BLOCKCHAIN (SỔ CÁI MINH BẠCH) --------
elif menu == "⛓️ Blockchain (Sổ cái)":
    st.markdown('<div class="fintech-title">Sổ cái Blockchain (SHA-256)</div>', unsafe_allow_html=True)
    st.markdown('<div class="fintech-subtitle">Mỗi giao dịch được mã hóa thành một khối (Block) liên kết bất biến chống sửa đổi dữ liệu.</div>', unsafe_allow_html=True)

    chain = build_blockchain(df)

    b1, b2, b3 = st.columns([1, 1, 1.5])
    b1.metric("Tổng số khối (Blocks)", f"{len(chain)} blocks")
    b2.metric("Thuật toán băm", "SHA-256")
    tamper_demo = b3.checkbox("🧪 Mô phỏng kẻ gian sửa lén Block #1 (Demo bảo mật)")

    if tamper_demo and len(chain) > 1:
        chain[1]["data"]["amount"] = 999999999

    is_valid, bad_idx = verify_chain(chain)
    if is_valid:
        st.success("✅ **CHUỖI HỢP LỆ (INTEGRITY VERIFIED):** Toàn bộ giao dịch trên sổ cái nguyên vẹn, không bị chỉnh sửa.")
    else:
        st.error(f"🚨 **CẢNH BÁO GIẢ MẠO!** Phát hiện dữ liệu bị thay đổi trái phép tại **Block #{bad_idx}**. Chuỗi mã băm SHA-256 không còn khớp!")

    for blk in reversed(chain):
        css_cls = "block-card-bad" if (not is_valid and blk["index"] == bad_idx) else "block-card"
        d = blk["data"]
        amount_str = fmt_vnd(d.get("amount", 0))
        st.markdown(f"""
        <div class="{css_cls}">
            <strong>Block #{blk['index']}</strong> &nbsp;•&nbsp; Ngày: <code>{blk['timestamp']}</code> &nbsp;•&nbsp;
            <strong>{d.get('tx_type', '')}</strong> | {d.get('category', '')} | <strong>{amount_str}</strong><br>
            <span style="color:#94a3b8;">Prev Hash:</span> <span class="hash-text">{blk['previous_hash']}</span><br>
            <span style="color:#94a3b8;">Curr Hash:</span> <span class="hash-text">{blk['hash']}</span>
        </div>
        """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)