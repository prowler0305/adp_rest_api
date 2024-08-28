import os
import tempfile

import pytest
from marshmallow import ValidationError

from adp_rest_api import create_app


def marshmallow_error_handler(error):
    # INFO: Should catch if the ValidationError was thrown due to other reasons using the marshmallow that isn't
    #  directly related to the schema fields validation. (e.g. request.form vs. request.get_json() throws a
    #  {'_schema': ['Invalid input type.']} error message.
    if error.data is None:
        print(f"{error.messages}")
        raise Exception
    return error.messages, 400


@pytest.fixture
def adp_test_app():
    """Create and config a new app instance for each test."""
    # INFO: Create a temporary file to isolate the database for each test
    # db_fd, db_path = tempfile.mkstemp()
    # INFO: create the app with TESTING turned on.
    adp_app = create_app(test_config=True)
    adp_app.app.register_error_handler(ValidationError, marshmallow_error_handler)
    yield adp_app

    # os.close(db_fd)
    # os.unlink(db_path)


@pytest.fixture()
def client(adp_test_app):
    """A test client for the app"""
    return adp_test_app.app.test_client()
