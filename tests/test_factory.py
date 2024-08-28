from adp_rest_api import create_app


def test_config(adp_test_app):
    assert adp_test_app.app.testing
