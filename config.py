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
    DATETIME_FORMAT = os.environ.get("datetime_format", "%Y-%m-%d %H:%M:%S")
    EMAIL_SERVICE_ENABLED = False
    MAIL_SERVER = "Corpmta.uscc.com"
    MAIL_PORT = 25
    MAIL_DEBUG = False
    MAIL_DEFAULT_SENDER = 'ADP_Public_Api_Service@noreply.com'
    DB_HOST = os.environ.get("db_host", "nprdedbautoeng.uscc.com")
    DB_PORT = os.environ.get("db_port", "5480")
    DB_NAME = os.environ.get("db_name", "cn_db")
    DB_USER = os.environ.get("db_user")
    DB_PASS = os.environ.get("db_pass")
    SQLALCHEMY_DATABASE_URI = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"


class LocalConfig(BaseConfig):
    DEBUG = strtobool(os.environ.get("DEBUG", "True"))
    PORT = int(os.environ.get("PORT", 5000))
    HOST = os.environ.get("HOST") or "localhost"
    PREFERRED_URL_SCHEME = "http"
    SQLALCHEMY_ECHO = False
    USE_RELOADER = True
    REALTIME_SERVICE_API = os.environ.get("realtime_service_api", f"http://{HOST}:5002/api/v1")


class DevelopmentConfig(BaseConfig):
    DEBUG = True
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")
    REALTIME_SERVICE_API = os.environ.get("realtime_service_api",
                                          f"https://adp-realtime-service.sa1038-dev.svc.cluster.local:{PORT}/api/v1")


class QaConfig(BaseConfig):
    DEBUG = True
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")
    REALTIME_SERVICE_API = os.environ.get("realtime_service_api",
                                          f"https://adp-realtime-service.sa1038-qa.svc.cluster.local:{PORT}/api/v1")


class UatConfig(BaseConfig):
    DEBUG = strtobool(os.environ.get("DEBUG", "True"))
    PORT = int(os.environ.get('PORT', 8080))
    HOST = os.environ.get('HOST') or '0.0.0.0'
    REALTIME_SERVICE_API = os.environ.get("realtime_service_api",
                                          f"https://adp-realtime-service.sa1038-uat.svc.cluster.local:{PORT}/api/v1")


class StgConfig(BaseConfig):
    DEBUG = False
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")
    REALTIME_SERVICE_API = os.environ.get("realtime_service_api",
                                          f"https://adp-realtime-service.sa1038-stg.svc.cluster.local:{PORT}/api/v1")


class ProductionConfig(BaseConfig):
    DEBUG = False
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")
    REALTIME_SERVICE_API = os.environ.get("realtime_service_api",
                                          f"https://adp-realtime-service.sa1038-prod.svc.cluster.local:{PORT}/api/v1")
