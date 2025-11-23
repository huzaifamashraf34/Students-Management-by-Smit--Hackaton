import uuid
from typing import Dict, Any


class ValidationError(ValueError):
    pass


class Student:
    """Represents a student with validation and serialization helpers."""

    def __init__(self, name: str, age: int, grade: str, gpa: float, student_id: str = None):
        self.id = student_id or str(uuid.uuid4())
        self.name = name.strip()
        self.age = int(age)
        self.grade = str(grade).strip()
        self.gpa = float(gpa)

        self._validate()

    def _validate(self):
        if not self.name:
            raise ValidationError("Name is required")
        if not (3 <= self.age <= 120):
            raise ValidationError("Age must be between 3 and 120")
        if self.gpa < 0 or self.gpa > 4.0:
            raise ValidationError("GPA must be between 0.0 and 4.0")
        if not self.grade:
            raise ValidationError("Grade/class is required")

    @property
    def performance(self) -> str:
        if self.gpa >= 3.5:
            return "Excellent"
        if self.gpa >= 2.5:
            return "Good"
        return "Needs Improvement"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "grade": self.grade,
            "gpa": self.gpa,
            "performance": self.performance,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Student":
        return cls(
            name=data.get("name", ""),
            age=data.get("age", 0),
            grade=data.get("grade", ""),
            gpa=data.get("gpa", 0.0),
            student_id=data.get("id"),
        )

    def update(self, **kwargs):
        if "name" in kwargs:
            self.name = str(kwargs["name"]).strip()
        if "age" in kwargs:
            self.age = int(kwargs["age"])
        if "grade" in kwargs:
            self.grade = str(kwargs["grade"])
        if "gpa" in kwargs:
            self.gpa = float(kwargs["gpa"])
        self._validate()
