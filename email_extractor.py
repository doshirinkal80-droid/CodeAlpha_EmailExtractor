import re

print("📧 Email Extractor - CodeAlpha Internship")

# Read input file
with open("input.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Extract emails using regex
emails = re.findall(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)

# Save extracted emails
with open("emails.txt", "w", encoding="utf-8") as file:
    for email in emails:
        file.write(email + "\n")

print("✅ Emails extracted successfully!")
print("📁 Saved in emails.txt")
