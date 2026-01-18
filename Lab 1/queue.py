from student import Student

class Queue:
    def __init__(self):
        self.elements = []
        self.front = -1
        self.rear = -1
        self.size = 0
    
    def is_empty(self):
        return self.size == 0
    
    def enqueue(self, student: Student) -> None:
        self.elements.append(student)
        
        if self.is_empty():
            self.front = 0
                
        self.rear += 1
        self.size += 1
        
    def dequeue(self) -> Student:
        if self.is_empty():
            return None
        
        dequeued = self.elements[self.front]
        
        self.size -= 1
        
        if self.size == 0:
            self.front = -1
            self.rear = -1
            self.elements = []
        else:
            self.front += 1
        
        return dequeued
    
    def size(self) -> int:
        return self.size