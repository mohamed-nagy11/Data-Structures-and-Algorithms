from doubly_linked_list import DoublyLinkedList
from student import Student

class Stack:
    def __init__(self):
        self.elements = DoublyLinkedList()

    def push(self, student: Student) -> None:
        self.elements.prepend(student)
    
    def pop(self) -> Student:
        if self.is_empty():
            return None
        
        popped_student = self.elements.head.student
        self.elements.delete_by_id(popped_student.get_id())
        return popped_student
    
    def peek(self) -> Student:
        if self.is_empty():
            return None
        return self.elements.head.student

    def is_empty(self) -> bool:
        return self.elements.head is None

    def size(self) -> int:
        return self.elements.count_nodes()
