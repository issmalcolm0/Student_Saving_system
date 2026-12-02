from models.student import Student
from models.administrator import Administrator
from models.savings_group import SavingsGroup
from models.contribution import Contribution


class SavingsService:
    """Coordinates registration, group management and contributions."""

    def __init__(self):
        self.__students = {}
        self.__groups = {}

    def register_student(self, student_id, name, email):
        if student_id in self.__students:
            raise ValueError("A student with this ID is already registered.")
        if any(s.email == email.strip().lower() for s in self.__students.values()):
            raise ValueError("A student with this email is already registered.")
        student = Student(student_id, name, email)
        self.__students[student_id] = student
        return student

    def create_group(
        self, student_id, name, description, target,
        contribution_amount, frequency, max_members
    ):
        student = self.get_student(student_id)
        admin = Administrator(student.student_id, student.name, student.email)
        group = SavingsGroup(
            name, description, target, contribution_amount,
            frequency, max_members, admin
        )
        self.__groups[group.group_id] = group
        return group

    def join_group(self, student_id, group_id):
        student = self.get_student(student_id)
        group = self.get_group(group_id)
        group.add_member(student)

    def make_contribution(self, student_id, group_id, amount, payment_method):
        student = self.get_student(student_id)
        group = self.get_group(group_id)
        if not any(m.student_id == student.student_id for m in group.members):
            raise ValueError("Join the group before making a contribution.")

        # Polymorphism: each payment subclass supplies its own process() behaviour.
        if not payment_method.process(amount):
            raise ValueError("Payment processing was unsuccessful.")

        contribution = Contribution(student, amount, payment_method)
        group.add_contribution(contribution)
        return contribution

    def get_student(self, student_id):
        try:
            return self.__students[student_id]
        except KeyError:
            raise ValueError("Student not found. Register the student first.")

    def get_group(self, group_id):
        try:
            return self.__groups[group_id]
        except KeyError:
            raise ValueError("Savings group not found.")

    def list_groups(self):
        return list(self.__groups.values())
