import time
attendance = ["Present", "Absent", "Present", "Present", "Absent", "Present"]
for x, status in enumerate(attendance, start=1):
    print(f"Student {x}: {status}")
    time.sleep(0.5)
print()
print("Attendance Summary")
print("======================")
print()
time.sleep(1)
print(f"Total Students: {len(attendance)}")
time.sleep(0.5)
print(f"Present: {attendance.count("Present")}")
time.sleep(0.5)
print(f"Absent: {attendance.count("Absent")}")
time.sleep(0.5)
