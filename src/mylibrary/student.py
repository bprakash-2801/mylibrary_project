from .person import Person

class Student(Person):
    def __init__(self, name: str, age: int, student_id: str):
        super().__init__(name, age)
        self.student_id = student_id

    def study(self, subject: str) -> str:
        return f"{self.name} is studying {subject}."