from student import Student
from queue import Queue

student1 = Student(1, "Nagy", [90.5, 85.0, 92.5, 88.0, 95.0])
student2 = Student(2, "Mohamed", [80.0, 85.0, 82.0, 88.0, 90.0])
student3 = Student(3, "Ahmed", [70.0, 75.0, 72.0, 78.0, 80.0])
student4 = Student(4, "Ali", [95.0, 90.0, 92.0, 88.0, 96.0])


print("=" * 50)
print("Test Queue")
print("=" * 50)

print("\n===== Test 1: Create Empty Queue =====")
queue = Queue()
print(f"queue.is_empty(): {queue.is_empty()}")
print(f"queue.size: {queue.size}")
print(f"Front index: {queue.front}, Rear index: {queue.rear}")
print(f"Queue elements: {queue.elements}")

print("\n===== Test 2: Enqueue =====")
print("\nEnqueue student1 (ID: 1, Name: Nagy):")
queue.enqueue(student1)
print(f"After enqueue, queue.is_empty(): {queue.is_empty()}")
print(f"queue.size: {queue.size}")
print(f"Front index: {queue.front}, Rear index: {queue.rear}")
print(f"Front element: ID: {queue.elements[queue.front].get_id()}, Name: {queue.elements[queue.front].get_name()}")

print("\nEnqueue student2 (ID: 2, Name: Mohamed):")
queue.enqueue(student2)
print(f"queue.size: {queue.size}")
print(f"Front index: {queue.front}, Rear index: {queue.rear}")
print(f"Front element: ID: {queue.elements[queue.front].get_id()}, Name: {queue.elements[queue.front].get_name()}")
print(f"Rear element: ID: {queue.elements[queue.rear].get_id()}, Name: {queue.elements[queue.rear].get_name()}")

print("\nEnqueue student3 (ID: 3, Name: Ahmed):")
queue.enqueue(student3)
print(f"queue.size: {queue.size}")
print(f"Front index: {queue.front}, Rear index: {queue.rear}")
print(f"Front element: ID: {queue.elements[queue.front].get_id()}, Name: {queue.elements[queue.front].get_name()}")
print(f"Rear element: ID: {queue.elements[queue.rear].get_id()}, Name: {queue.elements[queue.rear].get_name()}")

print("\nEnqueue student4 (ID: 4, Name: Ali):")
queue.enqueue(student4)
print(f"queue.size: {queue.size}")
print(f"Front index: {queue.front}, Rear index: {queue.rear}")
print(f"Front element: ID: {queue.elements[queue.front].get_id()}, Name: {queue.elements[queue.front].get_name()}")
print(f"Rear element: ID: {queue.elements[queue.rear].get_id()}, Name: {queue.elements[queue.rear].get_name()}")


print("\n===== Test 3: Dequeue =====")
print(f"\nCurrent queue size: {queue.size}")

while queue.size > 0:
    dequeued_student = queue.dequeue()
    
    if dequeued_student:
        print(f"Dequeued: ID: {dequeued_student.get_id()}, Name: {dequeued_student.get_name()}")
    else:
        print("Dequeued: None")
    
    print(f"After dequeue, queue.size: {queue.size}")
    print(f"Front index: {queue.front}, Rear index: {queue.rear}")
    
    if not queue.is_empty():
        print(f"New front element: ID: {queue.elements[queue.front].get_id()}, Name: {queue.elements[queue.front].get_name()}")
    else:
        print("Queue is empty")
        print(f"Queue elements after emptying: {queue.elements}")
    
print(f"\nQueue is now empty. Final size: {queue.size}")



print("\n===== Test 5: Test Empty Queue =====")
print(f"\nCurrent queue size: {queue.size}")
print(f"queue.is_empty(): {queue.is_empty()}")
print(f"Front index: {queue.front}, Rear index: {queue.rear}")
print(f"Queue elements: {queue.elements}")

print("\nTry to dequeue from empty queue:")
dequeue_empty = queue.dequeue()
print(f"dequeue() from empty queue returned: {dequeue_empty}")

