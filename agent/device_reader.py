# device_reader.py

from zk import ZK
from config import DEVICE_IP, DEVICE_PORT

def get_attendance_from_device():
    try:
        zk = ZK(DEVICE_IP, port=DEVICE_PORT, timeout=10)
        conn = zk.connect()

        conn.disable_device()

        attendance = conn.get_attendance()

        conn.enable_device()
        conn.disconnect()

        return attendance

    except Exception as e:
        print("❌ Error:", e)
        return []