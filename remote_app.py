import streamlit as st
import requests

CHANNEL_MAP = {
    "digi22": "1431864250833440859",
    "digi23": "1431862307570585681",
    "digi24": "1431862349140332645",
    "digi25": "1431862367930810458",
}

st.set_page_config(layout="wide")
st.title("Remote Control (Bấm nút)")

# --- Phần Cấu hình ---
base_url = st.text_input("URL (từ ngrok)", placeholder="https://abcd-123.ngrok.io")
secret_key = st.text_input("Secret Key", type="password", placeholder="mat-khau-bi-mat-cua-toi")

if not base_url or not secret_key:
    st.warning("Vui lòng nhập URL (ngrok) và Secret Key.")
    st.stop()

# --- Phần Điều khiển ---
st.header("Điều khiển")
selected_channel_name = st.selectbox("Chọn Kênh:", list(CHANNEL_MAP.keys()))
channel_id = CHANNEL_MAP[selected_channel_name]

col1, col2 = st.columns(2)

if col1.button(f"✅ Trigger 'DONE' (Kênh {selected_channel_name})", type="primary"):
    with st.spinner("Đang gửi lệnh 'DONE'..."):
        try:
            r = requests.post(
                f"{base_url}/remote/trigger_done",
                json={"secret": secret_key, "channel_id": channel_id}
            )
            st.json(r.json())
        except Exception as e:
            st.error(f"Lỗi kết nối: {e}")

if col2.button(f"⏭️ Skip 1 Task (Kênh {selected_channel_name})"):
    with st.spinner("Đang gửi lệnh 'SKIP'..."):
        try:
            r = requests.post(
                f"{base_url}/remote/skip_batch",
                json={
                    "secret": secret_key, 
                    "channel_id": channel_id, 
                    "skip_type": "single"
                }
            )
            st.json(r.json())
        except Exception as e:
            st.error(f"Lỗi kết nối: {e}")