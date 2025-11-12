import flask
import requests
from waitress import serve

app = flask.Flask(__name__)

# ===== CONFIG =====
# ĐẶT MỘT MẬT KHẨU BẢO VỆ DÀI VÀ KHÓ ĐOÁN Ở ĐÂY
SECRET_KEY = "day-la-mat-khau-bi-mat-cua-toi-123456789" 

PUBLIC_PORT = 5002 # Cổng cho gateway này
GUI_SERVER_URL = "http://127.0.0.1:5001" # Cổng của tool.exe
# ==================

def auth(request):
    if request.json.get("secret") != SECRET_KEY:
        raise Exception("Lỗi Xác Thực: Sai Secret Key!")

@app.route("/remote/trigger_done", methods=["POST"])
def remote_trigger():
    """ Mô phỏng bot bấm nút 'DONE' """
    try:
        auth(flask.request)
        channel_id = flask.request.json["channel_id"]

        r = requests.post(
            f"{GUI_SERVER_URL}/trigger_next_batch", 
            json={"channel_id": channel_id},
            timeout=5
        )
        return flask.jsonify({"status": "OK, Lệnh đã gửi đến EXE", "local_response": r.status_code})
    except Exception as e:
        return flask.jsonify({"status": "ERROR", "reason": str(e)}), 400

@app.route("/remote/skip_batch", methods=["POST"])
def remote_skip():
    """ Mô phỏng bot bấm nút 'SKIP' """
    try:
        auth(flask.request)
        payload = flask.request.json

        r = requests.post(
            f"{GUI_SERVER_URL}/skip_batch", 
            json={
                "channel_id": payload["channel_id"],
                "skip_type": payload.get("skip_type", "single")
            },
            timeout=5
        )
        return flask.jsonify({"status": "OK, Lệnh đã gửi đến EXE", "local_response": r.status_code})
    except Exception as e:
        return flask.jsonify({"status": "ERROR", "reason": str(e)}), 400

if __name__ == "__main__":
    print(f"Gateway (Người phiên dịch) đang chạy trên cổng {PUBLIC_PORT}...")
    print(f"Sẵn sàng nhận lệnh từ Internet (qua ngrok) và chuyển đến {GUI_SERVER_URL}")
    serve(app, host="127.0.0.1", port=PUBLIC_PORT, threads=8)