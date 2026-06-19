import unittest
from grade_manager import GradeManager


class TestGradeManager(unittest.TestCase):

    def setUp(self):
        self.manager = GradeManager()

    def test_add_student(self):
        self.manager.add_student("Mila", 80)
        self.assertEqual(len(self.manager.students), 1)

    def test_average(self):
        self.manager.add_student("Mila", 80)
        self.manager.add_student("John", 100)

        self.assertEqual(self.manager.get_average(), 90)

    def test_highest_mark(self):
        self.manager.add_student("Mila", 80)
        self.manager.add_student("John", 100)

        self.assertEqual(
            self.manager.get_highest_mark().name,
            "John"
        )

    def test_lowest_mark(self):
        self.manager.add_student("Mila", 80)
        self.manager.add_student("John", 100)

        self.assertEqual(
            self.manager.get_lowest_mark().name,
            "Mila"
        )

    def test_empty_average(self):
        self.assertEqual(
            self.manager.get_average(),
            0
        )


if __name__ == "__main__":
    unittest.main()