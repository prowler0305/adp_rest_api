import os
from flask import Flask

from adp_rest_api.models import db


def create_app(test_config: bool = False) -> Flask:
    """
    :return: Flask-Script Manager instantiated object
    """

    adp_rest_app = Flask(__name__)
    adp_rest_app.config.from_object(os.environ.get('app_env'))
    adp_rest_app.json.sort_keys = adp_rest_app.config.get("JSON_SORT_KEYS")
    if test_config:
        # INFO Turn on FLask TESTING configuration
        adp_rest_app.config.update(dict(TESTING=True))

    db.init_app(adp_rest_app)
    with adp_rest_app.app_context():
        from . import routes, app_handlers
        from adp_rest_api.resources import adp_rest_api
        adp_rest_api.init_app(adp_rest_app)

    adp_rest_app.logger.info(f"App Environment configured with {os.environ.get('app_env')} settings.")
    return adp_rest_app
