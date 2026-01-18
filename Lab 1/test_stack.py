from student import Student
from stack import Stack

student1 = Student(1, "Nagy", [90.5, 85.0, 92.5, 88.0, 95.0])
student2 = Student(2, "Mohamed", [80.0, 85.0, 82.0, 88.0, 90.0])
student3 = Student(3, "Ahmed", [70.0, 75.0, 72.0, 78.0, 80.0])
student4 = Student(4, "Ali", [95.0, 90.0, 92.0, 88.0, 96.0])

print("=" * 50)
print("Test Stack")
print("=" * 50)


print("\n===== Test 1: Create Empty Stack =====")
stack = Stack()
print(f"stack.is_empty(): {stack.is_empty()}")
print(f"stack.size(): {stack.size()}")
print(f"stack.peek(): {stack.peek()}")



print("\n===== Test 2: Push =====")
print("\nPush student1 (ID: 1, Name: Nagy):")
stack.push(student1)
print(f"After push, stack.is_empty(): {stack.is_empty()}")
print(f"size: {stack.size()}")
peek1 = stack.peek()
print(f"peek: ID: {peek1.get_id()}, Name: {peek1.get_name()}")

print("\nPush student2 (ID: 2, Name: Mohamed):")
stack.push(student2)
print(f"size: {stack.size()}")
peek2 = stack.peek()
print(f"peek: ID: {peek2.get_id()}, Name: {peek2.get_name()}")

print("\nPush student3 (ID: 3, Name: Ahmed):")
stack.push(student3)
print(f"size: {stack.size()}")
peek3 = stack.peek()
print(f"peek: ID: {peek3.get_id()}, Name: {peek3.get_name()}")

print("\nPush student4 (ID: 4, Name: Ali):")
stack.push(student4)
print(f"size: {stack.size()}")
peek4 = stack.peek()
print(f"peek(): ID: {peek4.get_id()}, Name: {peek4.get_name()}")



print("\n===== Test 3: Pop =====")
print(f"\nCurrent size: {stack.size()}")

print("\nPop from stack:")
while stack.size() > 0:
    popped_student = stack.pop()
    
    if popped_student:
        print(f"Popped: ID: {popped_student.get_id()}, Name: {popped_student.get_name()}")
    else:
        print("Popped: None")
    
    print(f"After pop, stack.size(): {stack.size()}")
    
    peek_student = stack.peek()
    if peek_student:
        print(f"stack.peek(): ID: {peek_student.get_id()}, Name: {peek_student.get_name()}")
    else:
        print("stack.peek(): None")
    
print(f"\nfinal size: {stack.size()}")

print("\n===== Test 4: Test Empty Stack =====")
print(f"\nCurrent stack size: {stack.size()}")
print(f"stack.is_empty(): {stack.is_empty()}")

print("\nTry to pop from empty stack:")
pop_empty = stack.pop()
print(f"pop() from empty stack returned: {pop_empty}")

print("\nTry to peek empty stack:")
peek_empty = stack.peek()
print(f"peek() on empty stack returned: {peek_empty}")


