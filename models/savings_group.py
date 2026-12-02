class SavingsGroup:
    _next_id = 1

    def __init__(
        self, name, description, target, contribution_amount,
        frequency, max_members, admin
    ):
        if not name.strip():
            raise ValueError("Group name cannot be empty.")
        if target <= 0 or contribution_amount <= 0:
            raise ValueError("Target and contribution must be greater than zero.")
        if contribution_amount > target:
            raise ValueError("Contribution cannot exceed the savings target.")
        if frequency not in ("Weekly", "Monthly"):
            raise ValueError("Frequency must be Weekly or Monthly.")
        if max_members < 2:
            raise ValueError("A group must allow at least two members.")

        self.__group_id = SavingsGroup._next_id
        SavingsGroup._next_id += 1
        self.__name = name.strip()
        self.__description = description.strip()
        self.__target = float(target)
        self.__contribution_amount = float(contribution_amount)
        self.__frequency = frequency
        self.__max_members = int(max_members)
        self.__admin = admin
        self.__members = [admin]
        self.__contributions = []

    @property
    def group_id(self):
        return self.__group_id

    @property
    def name(self):
        return self.__name

    @property
    def description(self):
        return self.__description

    @property
    def target(self):
        return self.__target

    @property
    def contribution_amount(self):
        return self.__contribution_amount

    @property
    def frequency(self):
        return self.__frequency

    @property
    def max_members(self):
        return self.__max_members

    @property
    def admin(self):
        return self.__admin

    @property
    def members(self):
        return tuple(self.__members)

    @property
    def contributions(self):
        return tuple(self.__contributions)

    @property
    def total_saved(self):
        return sum(item.amount for item in self.__contributions)

    def add_member(self, student):
        if any(member.student_id == student.student_id for member in self.__members):
            raise ValueError("This student is already a member.")
        if len(self.__members) >= self.__max_members:
            raise ValueError("The group has reached its membership limit.")
        self.__members.append(student)

    def add_contribution(self, contribution):
        if not any(
            member.student_id == contribution.student.student_id
            for member in self.__members
        ):
            raise ValueError("Only group members can make contributions.")
        if self.total_saved + contribution.amount > self.__target:
            raise ValueError("This contribution would exceed the group savings target.")
        self.__contributions.append(contribution)
