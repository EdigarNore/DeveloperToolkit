import pytest


@pytest.fixture
def student():
    return {
        "name": "Edgar",
        "marks": [70, 80, 90]
    }


def test_student_name(student):
    assert student["name"] == "Edgar"


def test_student_marks(student):
    assert len(student["marks"]) == 3


def test_student_average(student):
    average = sum(student["marks"]) / len(student["marks"])
    assert average == 80
