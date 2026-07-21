import re

emails = [
    "john@gmail.com",
    "abc123@yahoo.co.in",
    "hello@outlook.com",
    "wrong@email",
    "invalid@.com",
    "@gmail.com"
]

pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'

for email in emails:
    if re.fullmatch(pattern, email):
        print(email, "-> Valid")
    else:
        print(email, "-> Invalid")