from zk import ZK

zk = ZK("192.168.1.201", port=4370, timeout=5)

try:
    conn = zk.connect()
    print("✅ Connected to device")

    users = conn.get_users()
    print("👥 Users:", users)

    attendance = conn.get_attendance()
    print("📊 Attendance:", attendance)

    conn.disconnect()

except Exception as e:
    print("❌ Error:", e)
    