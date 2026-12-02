from models.user import User


class Student(User):
    """A registered student who can create or join savings groups."""

    def __init__(self, student_id: str, name: str, email: str):
        super().__init__(student_id, name, email)

    @property
    def student_id(self):
        return self.user_id

    def role_description(self):
        return "Student"
