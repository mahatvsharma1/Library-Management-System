class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow_limit(self):
        raise NotImplementedError

    def calculate_fine(self, days):
        raise NotImplementedError


class StudentMember(Member):
    def borrow_limit(self):
        return 3

    def calculate_fine(self, days):
        return days * 2


class FacultyMember(Member):
    def borrow_limit(self):
        return 5

    def calculate_fine(self, days):
        return days * 1