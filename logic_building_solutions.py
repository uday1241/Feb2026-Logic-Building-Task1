# Feb 2026 Internship - Logic Building Task 1
# All 5 problems solved

print("="*60)
print("TASK 1: User Login Check")
print("="*60)

# Task 1: User Login Check
username = "admin"
password = "1234"

if username == "admin" and password == "1234":
    print("Login Successful")
else:
    print("Invalid Credentials")

print("\n" + "="*60)
print("TASK 2: Pass / Fail Analyzer")
print("="*60)

# Task 2: Pass / Fail Analyzer
marks = [45, 78, 90, 33, 60]
pass_count = 0
fail_count = 0

for mark in marks:
    if mark >= 50:
        pass_count += 1
    else:
        fail_count += 1

print(f"Total Marks: {marks}")
print(f"Pass (>= 50): {pass_count} students")
print(f"Fail (< 50): {fail_count} students")
print(f"\nFinal Result:")
print(f"  - Passed: {pass_count}")
print(f"  - Failed: {fail_count}")

print("\n" + "="*60)
print("TASK 3: Simple Data Cleaner")
print("="*60)

# Task 3: Simple Data Cleaner
names = [" Alice ", "  bob  ", " CHARLIE "]
cleaned_names = []

for name in names:
    # Remove extra spaces and convert to lowercase
    cleaned_name = name.strip().lower()
    cleaned_names.append(cleaned_name)

print(f"Original Names: {names}")
print(f"Cleaned Names: {cleaned_names}")

print("\n" + "="*60)
print("TASK 4: Message Length Analyzer")
print("="*60)

# Task 4: Message Length Analyzer
messages = ["Hi", "Welcome to the platform", "OK"]
long_messages = []

print(f"Messages: {messages}")
print("\nMessage Analysis:")
for msg in messages:
    msg_len = len(msg)
    flag = "(Long)" if msg_len > 10 else ""
    print(f"  - '{msg}': {msg_len} characters {flag}")
    if msg_len > 10:
        long_messages.append(msg)

print(f"\nMessages longer than 10 characters: {len(long_messages)}")

print("\n" + "="*60)
print("TASK 5: Error Message Detector")
print("="*60)

# Task 5: Error Message Detector
logs = ["INFO", "ERROR", "WARNING", "ERROR"]
error_count = 0

for log in logs:
    if log == "ERROR":
        error_count += 1

print(f"System Logs: {logs}")
print(f"Total ERROR entries: {error_count}")

if __name__ == "__main__":
    pass
