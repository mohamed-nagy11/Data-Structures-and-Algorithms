class Student:
    def __init__(self, id: int, name: str, grades: list[float]):
        self.id = id
        self.name = name
        self.grades = grades

    def get_id(self) -> int:
        return self.id

    def get_name(self) -> str:
        return self.name

    def get_grades(self) -> list[float]:
        return self.grades
    
    def set_id(self, new_id: int) -> bool:
        if not isinstance(new_id, int):
            return False
        self.id = new_id
        return True
    
    def set_name(self, new_name: str) -> bool:
        if not isinstance(new_name, str):
            return False
        self.name = new_name
        return True
    
    def set_grades(self, new_grades: list[float]) -> int:
        if len(new_grades) != 5:
            return -1
        if not all(isinstance(grade, (float)) for grade in new_grades):
            return 0
        self.grades = new_grades
        return 1


