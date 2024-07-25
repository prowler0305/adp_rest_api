import os
from distutils.util import strtobool


class BaseConfig:
    SECRET_KEY = os.environ.get("adp_rest_api_secret_key") or "andrew_did_it"
    JSON_SORT_KEYS = False
    PROPAGATE_EXCEPTIONS = True
    THREADED = True
    PREFERRED_URL_SCHEME = "https"
    USE_RELOADER = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = 'postgresql://{}:{}@{}:{}/{}'.format(os.environ.get('db_user'),
                                                                   os.environ.get('db_pass'),
                                                                   os.environ.get('db_host'),
                                                                   os.environ.get('db_port'),
                                                                   os.environ.get('db_name'))


class LocalConfig(BaseConfig):
    DEBUG = strtobool(os.environ.get("DEBUG", "True"))
    PORT = int(os.environ.get("PORT", 5000))
    HOST = os.environ.get("HOST") or "localhost"
    PREFERRED_URL_SCHEME = "http"
    SQLALCHEMY_ECHO = False
    USE_RELOADER = True


class DevelopmentConfig(BaseConfig):
    DEBUG = True
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")


class QaConfig(BaseConfig):
    DEBUG = True
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")


class UatConfig(BaseConfig):
    DEBUG = strtobool(os.environ.get("DEBUG", "True"))
    PORT = int(os.environ.get('PORT', 8080))
    HOST = os.environ.get('HOST') or '0.0.0.0'


class StgConfig(BaseConfig):
    DEBUG = False
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")


class ProductionConfig(BaseConfig):
    DEBUG = False
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")
