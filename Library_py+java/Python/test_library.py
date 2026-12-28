import unittest
from datetime import date
from library_system import *

TODAY = date(2026, 12, 1)


class TestLibrary(unittest.TestCase):
    def setUp(self):
        self.lib = Library("Central University Library")
        self.books = [Book(f"B{i}", f"Book {i}", "Author", 2020, f"ISBN{i}") for i in range(1, 5)]
        self.books[0] = Book("B1", "Clean Code", "Robert Martin", 2008, "978-0132350884")
        self.mag = Magazine("M1", "Tech Monthly", "Editors", 2026, 12)
        self.dvd = DVD("D1", "Intro to OOP", "CS Dept", 2020, 90)
        for it in self.books + [self.mag, self.dvd]:
            self.lib.add_item(it)
        self.lib.register_member(Student("S1", "Ghada"))
        self.lib.register_member(Teacher("T1", "Taqwa"))

    def test_01_abstract_classes_cannot_be_instantiated(self):
        with self.assertRaises(TypeError):
            LibraryItem("X", "t", "a", 2020)
        with self.assertRaises(TypeError):
            Member("X", "n")

    def test_02_encapsulation_hides_private_data(self):
        with self.assertRaises(AttributeError):
            getattr(self.books[0], "__available")
        self.assertTrue(self.books[0].is_available())

    def test_03_polymorphic_fines(self):
        self.assertEqual(self.books[0].calculate_fine(3), 1.5)
        self.assertEqual(self.mag.calculate_fine(3), 0.75)
        self.assertEqual(self.dvd.calculate_fine(3), 6.0)

    def test_04_dvd_fine_is_capped(self):
        self.assertEqual(self.dvd.calculate_fine(20), 20.0)

    def test_05_borrow_sets_due_date_and_status(self):
        loan = self.lib.borrow_item("S1", "B1", TODAY)
        self.assertEqual(loan.due_date, date(2026, 12, 15))
        self.assertFalse(self.books[0].is_available())

    def test_06_borrow_unavailable_item_fails(self):
        self.lib.borrow_item("S1", "B1", TODAY)
        with self.assertRaises(ItemNotAvailableError):
            self.lib.borrow_item("T1", "B1", TODAY)

    def test_07_student_limit_is_three(self):
        for i in ("B1", "B2", "B3"):
            self.lib.borrow_item("S1", i, TODAY)
        with self.assertRaises(LoanLimitExceededError):
            self.lib.borrow_item("S1", "B4", TODAY)
        self.assertTrue(self.books[3].is_available())

    def test_08_teacher_limit_is_five(self):
        for i in ("B1", "B2", "B3", "B4", "M1"):
            self.lib.borrow_item("T1", i, TODAY)
        with self.assertRaises(LoanLimitExceededError):
            self.lib.borrow_item("T1", "D1", TODAY)

    def test_09_on_time_return_has_no_fine(self):
        self.lib.borrow_item("S1", "B1", TODAY)
        fine = self.lib.return_item("S1", "B1", date(2026, 12, 15))
        self.assertEqual(fine, 0.0)
        self.assertTrue(self.books[0].is_available())

    def test_10_late_return_fine_depends_on_member_type(self):
        self.lib.borrow_item("S1", "B1", TODAY)
        self.lib.borrow_item("T1", "B2", TODAY)
        self.assertEqual(self.lib.return_item("S1", "B1", date(2026, 12, 19)), 2.0)
        self.assertEqual(self.lib.return_item("T1", "B2", date(2026, 12, 19)), 1.0)

    def test_11_search_by_title_and_author(self):
        self.assertEqual([i.item_id for i in self.lib.search("clean")], ["B1"])
        self.assertEqual([i.item_id for i in self.lib.search("martin")], ["B1"])

    def test_12_unknown_ids_raise_not_found(self):
        with self.assertRaises(NotFoundError):
            self.lib.borrow_item("S9", "B1", TODAY)
        with self.assertRaises(NotFoundError):
            self.lib.borrow_item("S1", "Z9", TODAY)
        with self.assertRaises(NotFoundError):
            self.lib.return_item("S1", "B1", TODAY)

    def test_13_polymorphic_describe_and_periods(self):
        periods = [i.loan_period_days() for i in (self.books[0], self.mag, self.dvd)]
        self.assertEqual(periods, [14, 7, 3])
        self.assertTrue(self.dvd.describe().startswith("[DVD]"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
