from zk import ZK
import requests
from config import DEVICE_IP, PORT, API_URL

def sync_data():
    zk = ZK(DEVICE_IP, port= PORT, timeout=5)

    try:
        conn = zk.connect()
        print("✅ Connected to device")

        attendance = conn.get_attendance()

        print(f"📊 Total Records: {len(attendance)}")

        for record in attendance:
            data = {
        "company_code": "ABC001",
        "device_ip": "192.168.1.201",
        "employee_id": str(record.user_id),
        "timestamp": str(record.timestamp),
        "status": str(record.status)
    }

            try:
                res = requests.post(API_URL, json=data)
                print("✅ Sent:", data)
            except Exception as e:
                print("❌ API Error:", e)

        conn.disconnect()

    except Exception as e:
        print("❌ Device Error:", e)