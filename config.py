import os
from distutils.util import strtobool


class BaseConfig:
    BACKEND_DB_VENDOR = os.environ.get("backend_db_vendor", "oracle")
    JSON_SORT_KEYS = False
    PARTITION_DEBUG = strtobool(os.environ.get("partition_debug", "FALSE"))
    DEFINITION_DEBUG = strtobool(os.environ.get("definition_debug", "FALSE"))
    SECRET_KEY = os.environ.get("adp_rest_api_secret_key") or "andrew_did_it"
    PROPAGATE_EXCEPTIONS = True
    THREADED = True
    PREFERRED_URL_SCHEME = "https"
    USE_RELOADER = False
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    KPI_PLATFORM_CONFIG_FILE = os.environ.get("adp_platform_config_file")
    INTERNAL_DB_SCHEMA = os.environ.get("internal_schema", "ADP_DEV")
    SERVICE_NAME = os.environ.get("service_name", "ADPDEV_APP")
    SQLALCHEMY_PG_DATABASE_URI = 'postgresql://{}:{}@{}:{}/{}'.format(os.environ.get('db_user'),
                                                                      os.environ.get('db_pass'),
                                                                      os.environ.get('db_host'),
                                                                      os.environ.get('db_port'),
                                                                      os.environ.get('db_name'))
    SQLALCHEMY_ORACLE_DATABASE_URI = 'oracle+cx_oracle://{}:{}@(DESCRIPTION=(ADDRESS=(PROTOCOL=TCP)(HOST={})(PORT={}))(CONNECT_DATA=(SERVICE_NAME={})))/?encoding=UTF-8&nencoding=UTF-8'.format(
        os.environ.get('db_user'), os.environ.get('db_pass'), os.environ.get('db_host'), os.environ.get('db_port'),
        SERVICE_NAME)
    SQLALCHEMY_DATABASE_URI = SQLALCHEMY_ORACLE_DATABASE_URI if BACKEND_DB_VENDOR == 'oracle' else SQLALCHEMY_PG_DATABASE_URI
    SQLALCHEMY_ENGINE_OPTIONS = {
        "max_overflow": int(os.environ.get("internal_db_max_overflow", 15)),
        "pool_size": int(os.environ.get("internal_db_results_pool_size", 5)),
        "pool_timeout": int(os.environ.get("internal_db_results_pool_timeout", 30)),
        "pool_recycle": int(os.environ.get("results_pool_recycle", 900))
    }
    KINIT_LOCATION = os.environ.get("kinit_location", "/usr/bin/kinit")
    KEYTAB_FILE_LOC = os.environ.get("keytab_file".upper())
    KEYTAB_PRINCIPLE = os.environ.get("keytab_principle")
    KRB_REFRESH_TIME = int(os.environ.get("krb_refresh_time", "28800"))
    MAX_PER_PAGE_CAP = int(os.environ.get("max_per_page_cap", "5000"))
    SUPPORTED_TIME_AGGS = os.environ.get("supported_time_aggs", "1M,5M,QH,HR,DY,IW,MO,YR").split(',')

class LocalConfig(BaseConfig):
    DEBUG = strtobool(os.environ.get("DEBUG", "True"))
    PORT = int(os.environ.get("PORT", 5000))
    HOST = os.environ.get("HOST") or "localhost"
    KPI_API_URL = f"http://{HOST}:{PORT}/api/v1"
    PREFERRED_URL_SCHEME = "http"
    SQLALCHEMY_ECHO = False
    USE_RELOADER = True
    INTERNAL_DB_SCHEMA = os.environ.get("internal_schema", "ADP_DEV")


class DevelopmentConfig(BaseConfig):
    DEBUG = True
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")
    INTERNAL_DB_SCHEMA = os.environ.get("internal_schema", "ADP_DEV")


class QaConfig(BaseConfig):
    DEBUG = True
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")
    INTERNAL_DB_SCHEMA = os.environ.get("internal_schema", "ADP_SQA")


class UatConfig(BaseConfig):
    DEBUG = strtobool(os.environ.get("DEBUG", "True"))
    PORT = int(os.environ.get('PORT', 8080))
    HOST = os.environ.get('HOST') or '0.0.0.0'
    INTERNAL_DB_SCHEMA = os.environ.get("internal_schema", "ADP_UAT")


class StgConfig(BaseConfig):
    DEBUG = False
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")
    INTERNAL_DB_SCHEMA = os.environ.get("internal_schema", "ADP_STG")


class ProductionConfig(BaseConfig):
    DEBUG = False
    PORT = int(os.environ.get("PORT", 8080))
    HOST = os.environ.get("HOST", "0.0.0.0")
    INTERNAL_DB_SCHEMA = os.environ.get("internal_schema", "ADP_PRD")
