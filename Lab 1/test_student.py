from student import Student

print("=" * 50)
print("Test Student")
print("=" * 50)



print("\n===== Test 1: Create Student =====")
student1 = Student(1, "Nagy", [90.5, 85.0, 92.5, 88.0, 95.0])
print(f"ID = {student1.get_id()}")
print(f"Name = {student1.get_name()}")
print(f"Grades = {student1.get_grades()}")



print("\n===== Test 2: Set ID =====")
print(f"Original ID: {student1.get_id()}")

print("\nSet ID to 100:")
result1 = student1.set_id(100)
if result1:
    print("ID was successfully set to 100")
else:
    print("Failed to set ID to 100.")
print(f"New ID: {student1.get_id()}")

print("\nSet ID to 'Mohamed' (invalid string):")
result2 = student1.set_id("Mohamed")
if result2:
    print("ID was set to 'Mohamed'")
else:
    print("Failed to set ID to 'Mohamed'")
print(f"ID after invalid set_id: {student1.get_id()}")

print("\n===== Test 3: Set Name =====")
print(f"Original name: {student1.get_name()}")

print("\nSet name to 'Mohamed':")
result3 = student1.set_name("Mohamed")
if result3:
    print("Name was successfully set to 'Mohamed'")
else:
    print("Failed to set name to 'Mohamed'")
print(f"New name after set_name('Mohamed'): {student1.get_name()}")

print("\nSet name to 123:")
result4 = student1.set_name(123)
if result4:
    print("Name was set to 123")
else:
    print("Failed to set name to 123")
print(f"Name after invalid set_name: {student1.get_name()}")



print("\n===== Test 4: Set Grades =====")
print(f"Original grades: {student1.get_grades()}")

print("\nTest 4.1: Valid grades (5 floats)")
result5 = student1.set_grades([100.0, 99.0, 98.0, 97.0, 96.0])
print(f"set_grades([100.0, 99.0, 98.0, 97.0, 96.0]) returned: {result5}")
print(f"New grades after valid set_grades: {student1.get_grades()}")

print("\nTest 4.2: Wrong length (3 items instead of 5)")
result6 = student1.set_grades([100.0, 99.0, 98.0])
print(f"set_grades([100.0, 99.0, 98.0]) returned: {result6}")
print(f"Grades after wrong length set_grades: {student1.get_grades()}")

print("\nTest 4.3: Contains non-float value (invalid string)")
result7 = student1.set_grades([100.0, 99.0, 98.0, "Mohamed", 96.0])
print(f"set_grades([100.0, 99.0, 98.0, 'Mohamed', 96.0]) returned: {result7}")
print(f"Grades after invalid type set_grades: {student1.get_grades()}")

