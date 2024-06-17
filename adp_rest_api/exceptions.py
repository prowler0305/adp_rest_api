class InvalidJsonFormat(Exception):
    def __init__(self, error_data):
        self.error_data = error_data


class WriteAttributeError(Exception):
    """Custom Exception to be raised when trying to mutate a read-only class attribute property"""
    pass
