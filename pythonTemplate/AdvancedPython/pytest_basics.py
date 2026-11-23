def calculate_average(marks):
    if not marks:
        raise ValueError("Marks list cannot be empty.")

    return sum(marks) / len(marks)


def test_calculate_average():
    assert calculate_average([70, 80, 90]) == 80


def test_single_mark():
    assert calculate_average([75]) == 75


def test_decimal_average():
    assert calculate_average([70, 75]) == 72.5


def test_empty_marks():
    try:
        calculate_average([])
        assert False, "Expected ValueError"
    except ValueError:
        pass
