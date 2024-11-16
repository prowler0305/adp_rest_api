import os
from distutils.util import strtobool


class BaseConfig:
    SECRET_KEY = os.environ.get("adp_rest_api_secret_key") or "andrew_did_it"
    POD_HOSTNAME = os.environ.get("HOSTNAME", "ADP_REST_API")
    JSON_SORT_KEYS = False
    PROPAGATE_EXCEPTIONS = True
    THREADED = True
    PREFERRED_URL_SCHEME = "https"
    USE_RELOADER = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    CONFIG_FILE = os.environ.get("config_file")
    MAX_PER_PAGE_CAP = int(os.environ.get("max_per_page_cap", "5000"))
    DB_HOST = os.environ.get("db_host", "KPISDEV.USCC.COM")
    DB_PORT = os.environ.get("db_port", "1521")
    SERVICE_NAME = os.environ.get("service_name", "KPISDEV_APP")
    DB_USER = os.environ.get('db_user')
    DB_PASS = os.environ.get('db_pass')
    SQLALCHEMY_DATABASE_URI = f"oracle+cx_oracle://{DB_USER}:{DB_PASS}@(DESCRIPTION=(ADDRESS=(PROTOCOL=TCP)(HOST={DB_HOST})(PORT={DB_PORT}))(CONNECT_DATA=(SERVICE_NAME={SERVICE_NAME})))/?encoding=UTF-8&nencoding=UTF-8"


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
    DB_HOST = os.environ.get("db_host", "KPISDEV.USCC.COM")
    DB_PORT = os.environ.get("db_port", "1521")
    SERVICE_NAME = os.environ.get("service_name", "KPISDEV_APP")
    SQLALCHEMY_DATABASE_URI = f"oracle+cx_oracle://{BaseConfig.DB_USER}:{BaseConfig.DB_PASS}@(DESCRIPTION=(ADDRESS=(PROTOCOL=TCP)(HOST={DB_HOST})(PORT={DB_PORT}))(CONNECT_DATA=(SERVICE_NAME={SERVICE_NAME})))/?encoding=UTF-8&nencoding=UTF-8"
