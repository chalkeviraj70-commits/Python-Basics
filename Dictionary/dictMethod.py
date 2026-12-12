student = {
    "name": "Viraj",
    "age": 22,
    "city": "Dombivali"
}

# Keys
print(student.keys())

# Values
print(student.values())

# Items
print(student.items())

# Get
print(student.get("name"))

# Update
student.update({"age": 23})
print(student)

# Setdefault
student.setdefault("course", "Python")
print(student)

# Copy
newstudent = student.copy()
print(newstudent)

# Pop
student.pop("age")
print(student)

# Popitem
student.popitem()
print(student)

# Clear
student.clear()
print(student)