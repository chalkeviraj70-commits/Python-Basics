numbers = [10, 20, 30, 40]

# Append
numbers.append(50)
print(numbers)

# Insert
numbers.insert(1, 15)
print(numbers)

# Extend
numbers.extend([60, 70])
print(numbers)

# Remove
numbers.remove(30)
print(numbers)

# Pop
numbers.pop()
print(numbers)

# Sort
numbers.sort()
print(numbers)

# Reverse
numbers.reverse()
print(numbers)

# Count
print(numbers.count(10))

# Index
print(numbers.index(20))

# Copy
newlist = numbers.copy()
print(newlist)

# Clear
numbers.clear()
print(numbers)