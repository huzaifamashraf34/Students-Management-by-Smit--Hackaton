from typing import List, Optional, Dict, Any
from models.student import Student, ValidationError


class NotFoundError(Exception):
    pass


class StudentManager:
    def __init__(self, storage):
        self.storage = storage
        self._load()

    def _load(self):
        raw = self.storage.load()
        self.students: List[Student] = [Student.from_dict(item) for item in raw]

    def _persist(self):
        self.storage.save([s.to_dict() for s in self.students])

    def list_students(self) -> List[Student]:
        return list(self.students)

    def add_student(self, name: str, age: int, grade: str, gpa: float) -> Student:
        s = Student(name=name, age=age, grade=grade, gpa=gpa)
        self.students.append(s)
        self._persist()
        return s

    def find(self, student_id: str) -> Student:
        for s in self.students:
            if s.id == student_id:
                return s
        raise NotFoundError("Student not found")

    def update_student(self, student_id: str, **kwargs) -> Student:
        s = self.find(student_id)
        s.update(**kwargs)
        self._persist()
        return s

    def delete_student(self, student_id: str) -> None:
        s = self.find(student_id)
        self.students.remove(s)
        self._persist()

    def search(self, name: Optional[str] = None, grade: Optional[str] = None,
               min_age: Optional[int] = None, max_age: Optional[int] = None,
               performance: Optional[str] = None) -> List[Student]:
        results = self.students
        if name:
            q = name.strip().lower()
            results = [s for s in results if q in s.name.lower()]
        if grade:
            results = [s for s in results if s.grade.lower() == grade.strip().lower()]
        if min_age is not None:
            results = [s for s in results if s.age >= min_age]
        if max_age is not None:
            results = [s for s in results if s.age <= max_age]
        if performance:
            perf = performance.strip().lower()
            results = [s for s in results if s.performance.lower() == perf]
        return results
