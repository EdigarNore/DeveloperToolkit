import unittest
from unittest.mock import Mock


def get_student_name(database, student_id):
    return database.get_student(student_id)


class TestStudentDatabase(unittest.TestCase):

    def test_get_student_name(self):
        # Create a fake database
        fake_database = Mock()

        # Define the fake database response
        fake_database.get_student.return_value = "Edgar"

        # Call the function
        result = get_student_name(fake_database, 101)

        # Check the result
        self.assertEqual(result, "Edgar")

        # Verify the database method was called correctly
        fake_database.get_student.assert_called_once_with(101)


if __name__ == "__main__":
    unittest.main()
