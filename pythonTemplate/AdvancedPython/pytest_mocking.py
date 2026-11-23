from unittest.mock import Mock


def get_student(database, student_id):
    return database.get_student(student_id)


def test_get_student():
    # Create a fake database
    fake_database = Mock()

    # Define the expected response
    fake_database.get_student.return_value = {
        "id": 101,
        "name": "Edgar"
    }

    # Call the function
    result = get_student(fake_database, 101)

    # Verify the result
    assert result["name"] == "Edgar"
    assert result["id"] == 101

    # Verify the method call
    fake_database.get_student.assert_called_once_with(101)
