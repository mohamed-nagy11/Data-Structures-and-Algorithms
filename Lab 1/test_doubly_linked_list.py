from student import Student
from doubly_linked_list import DoublyLinkedList

print("=" * 50)
print("Test Doubly Linked List")
print("=" * 50)

student1 = Student(1, "Nagy", [90.5, 85.0, 92.5, 88.0, 95.0])
student2 = Student(2, "Mohamed", [80.0, 85.0, 82.0, 88.0, 90.0])
student3 = Student(3, "Ahmed", [70.0, 75.0, 72.0, 78.0, 80.0])
student4 = Student(4, "Ali", [95.0, 90.0, 92.0, 88.0, 96.0])
student5 = Student(5, "Nagy", [95.0, 90.0, 92.0, 88.0, 96.0])


print("\n===== Test 1: Create Doubly Linked List and Append =====")
dll = DoublyLinkedList()
print(f"Initial count: {dll.count_nodes()}")
print(f"Head: {dll.head}")
print(f"Tail: {dll.tail}")

print("\nAppend student1 (ID: 1, Name: Nagy):")
dll.append(student1)
print(f"Count after first append: {dll.count_nodes()}")
print(f"Head ID: {dll.head.student.get_id()}")
print(f"Tail ID: {dll.tail.student.get_id()}")

print("\nAppend student2 (ID: 2, Name: Mohamed):")
dll.append(student2)
print(f"Count after second append: {dll.count_nodes()}")
print(f"Head ID: {dll.head.student.get_id()}")
print(f"Tail ID: {dll.tail.student.get_id()}")

print("\nAppend student3 (ID: 3, Name: Ahmed):")
dll.append(student3)
print(f"Count after third append: {dll.count_nodes()}")
print(f"Head ID: {dll.head.student.get_id()}")
print(f"Tail ID: {dll.tail.student.get_id()}")



print("\n===== Test 2: Prepend =====")
print("\nPrepend student4 (ID: 4, Name: Ali):")
dll.prepend(student4)
print(f"Count after prepend: {dll.count_nodes()}")
print(f"Head ID: {dll.head.student.get_id()}")
print(f"Tail ID: {dll.tail.student.get_id()}")



print("\n===== Test 3: Delete by ID =====")
print(f"Current count: {dll.count_nodes()}")

print("\nDelete student with ID 2 (middle):")
result1 = dll.delete_by_id(2)
print(f"delete_by_id(2) returned: {result1}")
print(f"Count after deletion: {dll.count_nodes()}")
print(f"Head ID: {dll.head.student.get_id()}")
print(f"Tail ID: {dll.tail.student.get_id()}")

print("\nDelete student with ID 4 (head):")
result2 = dll.delete_by_id(4)
print(f"delete_by_id(4) returned: {result2}")
print(f"Count after deletion: {dll.count_nodes()}")
print(f"Head ID: {dll.head.student.get_id()}")
print(f"Tail ID: {dll.tail.student.get_id()}")

print("\nDelete student with ID 999 (does not exist):")
result3 = dll.delete_by_id(999)
print(f"delete_by_id(999) returned: {result3}")
print(f"Count after trying to delete non-existent: {dll.count_nodes()}")

print("\n===== Test 4: Search by Name =====")
dll2 = DoublyLinkedList()
dll2.append(student1)  # Nagy
dll2.append(student2)  # Mohamed
dll2.append(student3)  # Ahmed
dll2.append(student5)  # Nagy

print("\nSearch for name 'Nagy':")
results1 = dll2.search_by_name("Nagy")
print(f"Found {len(results1)} student(s) named 'Nagy':")
for student in results1:
    print(f"ID: {student.get_id()}, Name: {student.get_name()}")

print("\nSearch for name 'Mohamed':")
results2 = dll2.search_by_name("Mohamed")
print(f"Found {len(results2)} student(s) named 'Mohamed':")
for student in results2:
    print(f"ID: {student.get_id()}, Name: {student.get_name()}")

print("\nSearch for name 'Omar' (does not exist):")
results3 = dll2.search_by_name("Omar")
print(f"Found {len(results3)} student(s) named 'Omar'")

print("\n===== Test 5: Search by ID =====")
print(f"\nSearch for ID 1:")
student_found1 = dll2.search_by_id(1)
if student_found1:
    print(f"Found: ID: {student_found1.get_id()}, Name: {student_found1.get_name()}")
else:
    print("Student not found")

print(f"\nSearch for ID 10 (does not exist):")
student_found2 = dll2.search_by_id(10)
if student_found2:
    print(f"Found: ID: {student_found2.get_id()}, Name: {student_found2.get_name()}")
else:
    print("Student not found")



print("\n===== Test 6: Display Forward =====")
print("Displaying forward:")
dll2.display_forward()



print("\n===== Test 8: Display Backward =====")
print("\nDisplaying backward:")
dll2.display_backward()

