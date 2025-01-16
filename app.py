import logging

from flask.logging import default_handler

from adp_rest_api import create_app

adp_rest_app = create_app()

if __name__ != "__main__":
    gunicorn_logger = logging.getLogger("gunicorn.error")
    adp_rest_app.logger.handlers = gunicorn_logger.handlers
    adp_rest_app.logger.setLevel(gunicorn_logger.level)
    adp_rest_app.logger.removeHandler(default_handler)

if __name__ == '__main__':
    adp_rest_app.run(host=adp_rest_app.config.get("HOST"), port=adp_rest_app.config.get("PORT"))
