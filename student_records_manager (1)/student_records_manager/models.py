"""Data models for the Student Records Manager."""


class Record:
    """Base class shared by students and courses."""

    def __init__(self, record_id, name):
        self.record_id = str(record_id).strip()
        self.name = str(name).strip()

    def to_dict(self):
        return {"id": self.record_id, "name": self.name}


class Student(Record):
    """A student record. Student inherits from Record."""

    def __init__(self, student_id, name, email="", phone="", enrolled_courses=None):
        super().__init__(student_id, name)
        self.email = str(email).strip()
        self.phone = str(phone).strip()
        self.enrolled_courses = list(enrolled_courses or [])

    def to_dict(self):
        data = super().to_dict()
        data.update({"email": self.email, "phone": self.phone,
                     "enrolled_courses": self.enrolled_courses})
        return data

    @classmethod
    def from_dict(cls, data):
        return cls(data.get("id", ""), data.get("name", ""),
                   data.get("email", ""), data.get("phone", ""),
                   data.get("enrolled_courses", []))


class Course(Record):
    """A course record. Course inherits from Record."""

    def __init__(self, course_id, name, instructor="", description=""):
        super().__init__(course_id, name)
        self.instructor = str(instructor).strip()
        self.description = str(description).strip()

    def to_dict(self):
        data = super().to_dict()
        data.update({"instructor": self.instructor, "description": self.description})
        return data

    @classmethod
    def from_dict(cls, data):
        return cls(data.get("id", ""), data.get("name", ""),
                   data.get("instructor", ""), data.get("description", ""))
