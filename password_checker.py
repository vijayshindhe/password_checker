import re
import random
import string
import hashlib
import sqlite3
import time

conn = sqlite3.connect("password_history.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS passwords (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    password_hash TEXT UNIQUE
)
""")
conn.commit()

common_passwords = [
    "password", "123456", "123456789",
    "qwerty", "admin", "welcome",
    "password123", "letmein"
]

# Generate a strong random password
def generate_strong_password(length=14):
    characters = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits +
        "!@#$%^&*"
    )

    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice("!@#$%^&*")
    ]

    password += random.choices(characters, k=length - 4)
    random.shuffle(password)

    return ''.join(password)

# Hash password using SHA-256
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Check password reuse
def password_used_before(password_hash):
    cursor.execute(
        "SELECT * FROM passwords WHERE password_hash=?",
        (password_hash,)
    )
    return cursor.fetchone() is not None

# Store password hash
def save_password(password_hash):
    try:
        cursor.execute(
            "INSERT INTO passwords(password_hash) VALUES(?)",
            (password_hash,)
        )
        conn.commit()
    except:
        pass

# Analyze password strength
def analyze_password(password):
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 3
    elif len(password) >= 8:
        score += 2
    else:
        feedback.append("Increase password length.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 2
    else:
        feedback.append("Add special characters.")

    if password.lower() in common_passwords:
        feedback.append("Avoid common passwords.")
        score -= 3

    score = max(score, 0)

    if score <= 3:
        strength = "WEAK"
        crack_time = "Few Minutes"
    elif score <= 6:
        strength = "MODERATE"
        crack_time = "Several Months"
    else:
        strength = "STRONG"
        crack_time = "Many Years"

    return strength, score, feedback, crack_time


print("\n" + "=" * 55)
print("          PASSWORD STRENGTH ANALYZER")
print("=" * 55)

password = input("\nEnter a password: ")

print("\nAnalyzing Password Security...\n")

for i in range(0, 101, 10):
    bar = "█" * (i // 10)
    print(f"\r[{bar:<10}] {i}%", end="", flush=True)
    time.sleep(0.15)

print("\n")

strength, score, feedback, crack_time = analyze_password(password)

print("-" * 55)
print("             PASSWORD ANALYSIS REPORT")
print("-" * 55)

print(f"Password Length : {len(password)} characters")
print(f"Strength        : {strength}")
print(f"Score           : {score}/8")

meter = "█" * score + "░" * (8 - score)
print(f"Strength Meter  : [{meter}]")

if strength == "WEAK":
    print("Security Status : Needs Improvement")
elif strength == "MODERATE":
    print("Security Status : Acceptable")
else:
    print("Security Status : Secure")

print(f"Estimated Crack Time : {crack_time}")

if feedback:
    print("\nSuggestions:")
    for item in feedback:
        print(f"• {item}")

if strength != "STRONG":
    print("\nSuggested Strong Password:")
    print(generate_strong_password())

password_hash = hash_password(password)

print("\nSHA-256 Hash:")
print(password_hash)

if password_used_before(password_hash):
    print("\nWARNING: This password has been used before!")
else:
    save_password(password_hash)
    print("\nPassword is unique and stored securely.")

print("\n" + "-" * 55)

if strength == "STRONG":
    print("Great job! Your password follows good security practices.")
elif strength == "MODERATE":
    print("Good effort! A few improvements can make your password even stronger.")
else:
    print("Keep going! Try the suggestions above to create a stronger password.")

print("\nGood luck and stay secure! 🔐")
print("-" * 55)

conn.close()