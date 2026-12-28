"""Library Management System - OOP project (Python version)."""
from abc import ABC, abstractmethod
from datetime import date, timedelta


# ---------- Custom exceptions ----------
class LibraryError(Exception):
    """Base class for all library errors."""


class ItemNotAvailableError(LibraryError):
    """Raised when borrowing an item that is already on loan."""


class LoanLimitExceededError(LibraryError):
    """Raised when a member exceeds the allowed number of loans."""


class NotFoundError(LibraryError):
    """Raised when an item, member or loan does not exist."""


# ---------- Library items (Abstraction + Inheritance) ----------
class LibraryItem(ABC):
    def __init__(self, item_id, title, author, year):
        self.__item_id = item_id          # private attributes (Encapsulation)
        self.__title = title
        self.__author = author
        self.__year = year
        self.__available = True

    @property
    def item_id(self):
        return self.__item_id

    @property
    def title(self):
        return self.__title

    @property
    def author(self):
        return self.__author

    def is_available(self):
        return self.__available

    def mark_borrowed(self):
        if not self.__available:
            raise ItemNotAvailableError(f"'{self.__title}' is already borrowed")
        self.__available = False

    def mark_returned(self):
        self.__available = True

    @abstractmethod
    def loan_period_days(self):
        """How many days the item may be borrowed."""

    @abstractmethod
    def daily_fine(self):
        """Fine per late day."""

    def calculate_fine(self, days_late):
        return max(0, days_late) * self.daily_fine()

    def describe(self):
        return f"[{type(self).__name__}] {self.__title} - {self.__author} ({self.__year})"


class Book(LibraryItem):
    def __init__(self, item_id, title, author, year, isbn):
        super().__init__(item_id, title, author, year)
        self.__isbn = isbn

    @property
    def isbn(self):
        return self.__isbn

    def loan_period_days(self):
        return 14

    def daily_fine(self):
        return 0.50


class Magazine(LibraryItem):
    def __init__(self, item_id, title, author, year, issue_number):
        super().__init__(item_id, title, author, year)
        self.__issue_number = issue_number

    @property
    def issue_number(self):
        return self.__issue_number

    def loan_period_days(self):
        return 7

    def daily_fine(self):
        return 0.25


class DVD(LibraryItem):
    MAX_FINE = 20.0

    def __init__(self, item_id, title, author, year, duration_minutes):
        super().__init__(item_id, title, author, year)
        self.__duration_minutes = duration_minutes

    @property
    def duration_minutes(self):
        return self.__duration_minutes

    def loan_period_days(self):
        return 3

    def daily_fine(self):
        return 2.00

    def calculate_fine(self, days_late):          # method overriding
        return min(super().calculate_fine(days_late), self.MAX_FINE)


# ---------- Members (Abstraction + Inheritance) ----------
class Member(ABC):
    def __init__(self, member_id, name):
        self.__member_id = member_id
        self.__name = name
        self.__loans = []

    @property
    def member_id(self):
        return self.__member_id

    @property
    def name(self):
        return self.__name

    def active_loans(self):
        return list(self.__loans)                 # defensive copy

    def can_borrow(self):
        return len(self.__loans) < self.max_loans()

    def add_loan(self, loan):
        if not self.can_borrow():
            raise LoanLimitExceededError(
                f"{self.__name} reached the limit of {self.max_loans()} loans")
        self.__loans.append(loan)

    def remove_loan(self, loan):
        self.__loans.remove(loan)

    @abstractmethod
    def max_loans(self):
        """Maximum simultaneous loans."""

    @abstractmethod
    def fine_factor(self):
        """Multiplier applied to fines."""


class Student(Member):
    def max_loans(self):
        return 3

    def fine_factor(self):
        return 1.0


class Teacher(Member):
    def max_loans(self):
        return 5

    def fine_factor(self):
        return 0.5


# ---------- Loan ----------
class Loan:
    def __init__(self, item, member, loan_date):
        self.__item = item
        self.__member = member
        self.__loan_date = loan_date
        self.__due_date = loan_date + timedelta(days=item.loan_period_days())
        self.__return_date = None

    @property
    def item(self):
        return self.__item

    @property
    def member(self):
        return self.__member

    @property
    def due_date(self):
        return self.__due_date

    @property
    def return_date(self):
        return self.__return_date

    def days_late(self, on_date):
        return max(0, (on_date - self.__due_date).days)

    def close(self, return_date):
        self.__return_date = return_date
        late = self.days_late(return_date)
        return self.__member.fine_factor() * self.__item.calculate_fine(late)


# ---------- Catalog and Library ----------
class Catalog:
    def __init__(self):
        self.__items = {}

    def add(self, item):
        self.__items[item.item_id] = item

    def find_by_id(self, item_id):
        if item_id not in self.__items:
            raise NotFoundError(f"Item {item_id} not found")
        return self.__items[item_id]

    def search(self, keyword):
        k = keyword.lower()
        return [i for i in self.__items.values()
                if k in i.title.lower() or k in i.author.lower()]


class Library:
    def __init__(self, name):
        self.__name = name
        self.__catalog = Catalog()                # Composition
        self.__members = {}                       # Aggregation
        self.__loans = []

    def add_item(self, item):
        self.__catalog.add(item)

    def register_member(self, member):
        self.__members[member.member_id] = member

    def search(self, keyword):
        return self.__catalog.search(keyword)

    def __find_member(self, member_id):
        if member_id not in self.__members:
            raise NotFoundError(f"Member {member_id} not found")
        return self.__members[member_id]

    def borrow_item(self, member_id, item_id, today):
        member = self.__find_member(member_id)
        item = self.__catalog.find_by_id(item_id)
        if not member.can_borrow():
            raise LoanLimitExceededError(
                f"{member.name} reached the limit of {member.max_loans()} loans")
        item.mark_borrowed()
        loan = Loan(item, member, today)
        member.add_loan(loan)
        self.__loans.append(loan)
        return loan

    def return_item(self, member_id, item_id, today):
        member = self.__find_member(member_id)
        for loan in member.active_loans():
            if loan.item.item_id == item_id:
                fine = loan.close(today)
                loan.item.mark_returned()
                member.remove_loan(loan)
                return fine
        raise NotFoundError(f"No active loan of {item_id} for {member_id}")


if __name__ == "__main__":
    lib = Library("Central University Library")
    lib.add_item(Book("B1", "Clean Code", "Robert Martin", 2008, "978-0132350884"))
    lib.add_item(DVD("D1", "Intro to OOP", "CS Dept", 2020, 90))
    s = Student("S1", "Ghada")
    lib.register_member(s)
    loan = lib.borrow_item("S1", "B1", date(2026, 12, 1))
    print("Due date:", loan.due_date)
    print("Fine:", lib.return_item("S1", "B1", date(2026, 12, 19)))
