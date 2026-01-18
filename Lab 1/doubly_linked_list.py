from student import Student

class Node:
    def __init__(self, student: Student):
        self.student = student
        self.next = None
        self.prev = None
        
class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, student: Student) -> None:
        new_node = Node(student)
        
        # if the list is empty
        if not self.head:
            self.head = new_node
            self.tail = new_node
        # if the list is not empty
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
    
    def prepend(self, student: Student) -> None:
        new_node = Node(student)
        
        # if the list is empty
        if not self.head:
            self.head = new_node
            self.tail = new_node
        # if the list is not empty
        else:
            self.head.prev = new_node
            new_node.next = self.head
            self.head = new_node
        
    def delete_by_id(self, student_id: int) -> bool:
        current = self.head
        
        while current:
            if current.student.get_id() == student_id:
                # if it is the only node in the list
                if current.prev is None and current.next is None:
                    self.head = None
                    self.tail = None
                # if it is the head
                elif current == self.head:
                    self.head = self.head.next
                    self.head.prev = None
                # if it is the tail
                elif current == self.tail:
                    self.tail = self.tail.prev
                    self.tail.next = None
                # if it is in the middle
                else:
                    current.prev.next = current.next
                    current.next.prev = current.prev
                return True
            current = current.next
        return False
    
    def search_by_name(self, name: str) -> list[Student]:
        found = []
        current = self.head
        
        while current:
            if current.student.get_name() == name:
                found.append(current.student)
            current = current.next
        return found
    
    def search_by_id(self, student_id: int) -> Student:
        current = self.head
        
        while current:
            if current.student.get_id() == student_id:
                return current.student
            current = current.next
        return None
    
    def count_nodes(self) -> int:
        count = 0
        current = self.head
        
        while current:
            count += 1
            current = current.next
        return count
    
    def display_forward(self) -> None:
        current = self.head
        
        while current:
            print(f"name: {current.student.get_name()}")
            print(f"id: {current.student.get_id()}")
            print(f"grades: {current.student.get_grades()}\n")
            current = current.next
        
    def display_backward(self) -> None:
        current = self.tail
        
        while current:
            print(f"name: {current.student.get_name()}")
            print(f"id: {current.student.get_id()}")
            print(f"grades: {current.student.get_grades()}\n")
            current = current.prev
    
    