import json

data = {
    "student_name": "Rahul",
    "usn": "4KV23CS001",
    "status": "Present"
}

# Dictionary → JSON string
json_text = json.dumps(data)

# JSON string → bytes
body = json_text.encode("utf-8")

print(body)
print(type(body))