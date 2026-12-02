from models.student import Student


class Administrator(Student):
    """A student who has administrative responsibility for a group."""

    def role_description(self):
        return "Group Administrator"
