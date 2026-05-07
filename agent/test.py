from device_reader import get_attendance_from_device

print("🚀 Testing device...\n")

data = get_attendance_from_device()

print("\n✅ Done")
print("Total:", len(data))