import unittest


class TestStudent(unittest.TestCase):

    def setUp(self):
        # Runs before every test
        self.student = {
            "name": "Edgar",
            "marks": [70, 80, 90]
        }

    def tearDown(self):
        # Runs after every test
        self.student = None

    def test_student_name(self):
        self.assertEqual(self.student["name"], "Edgar")

    def test_student_marks(self):
        self.assertEqual(len(self.student["marks"]), 3)

    def test_student_average(self):
        average = sum(self.student["marks"]) / len(self.student["marks"])
        self.assertEqual(average, 80)


if __name__ == "__main__":
    unittest.main()
