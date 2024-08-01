import json
import logging
import os

import sys
from flask import Flask
from flask_cors import CORS


from flask_migrate import Migrate, MigrateCommand
from flask_script import Manager, Server

from adp_rest_api.models import db

migrate = Migrate()


def create_app(test_config: bool = False) -> Manager:
    """
    :return: Flask-Script Manager instantiated object
    """

    logging.basicConfig(format='%(asctime)s: %(levelname)s %(module)s|%(funcName)s|%(lineno)d: %(message)s')
    adp_rest_api = Flask(__name__)
    adp_rest_api.config.from_object(os.environ.get('app_env'))
    if test_config:
        # INFO Turn on FLask TESTING configuration
        adp_rest_api.config.update(dict(TESTING=True))

    cors = CORS(adp_rest_api, resources={r"/api/*": {"origins": "*"}})
    db.init_app(adp_rest_api)
    manager = Manager(adp_rest_api)
    migrate.init_app(adp_rest_api, db, compare_type=True)
    manager.add_command("db", MigrateCommand)
    if "runserver" in sys.argv or test_config:
        manager.add_command("runserver", Server(use_debugger=adp_rest_api.config.get("DEBUG"),
                                                threaded=adp_rest_api.config.get('THREADED'),
                                                port=adp_rest_api.config.get('PORT'),
                                                host=adp_rest_api.config.get('HOST'),
                                                use_reloader=adp_rest_api.config.get('USE_RELOADER')))

        with adp_rest_api.app_context():
            from . import routes, app_handlers
            from adp_rest_api.resources import adp_rest_api_api
            adp_rest_api_api.init_app(adp_rest_api)
        
        adp_rest_api.logger.info(f"App Environment configured with {os.environ.get('app_env')} settings.")
    return manager
