student = {
    "name": "Viraj",
    "age": 22,
    "city": "Dombivali"
}

# Remove specific key
student.pop("age")
print(student)

# Delete using del
del student["city"]
print(student)

# Remove all elements
student.clear()
print(student)