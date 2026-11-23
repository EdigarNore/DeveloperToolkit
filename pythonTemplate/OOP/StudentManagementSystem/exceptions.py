class StudentNotFoundError(Exception):
    """Raised when a student cannot be found."""
    pass


class DuplicateStudentError(Exception):
    """Raised when a student ID already exists."""
    pass


class InvalidMarkError(Exception):
    """Raised when a mark is outside the allowed range."""
    pass
