from flask import current_app as adp_rest_api_app

from marshmallow import ValidationError

from adp_rest_api.exceptions import InvalidJsonFormat
from dynamic_config import DynamicConfig
from adp_rest_api.resources.errors import InternalServerError


@adp_rest_api_app.errorhandler(ValidationError)
def marshmallow_error_handler(error):
    # INFO: Should catch if the ValidationError was thrown due to other reasons using the marshmallow that isn't
    #  directly related to the schema fields validation. (e.g. request.form vs. request.get_json() throws a
    #  {'_schema': ['Invalid input type.']} error message.
    if error.data is None:
        adp_rest_api_app.logger.error(f"{error.messages}")
        raise InternalServerError
    return error.messages, 400


"""
************************** Dynamic ConfigMap before_request() registered functions SECTION *****************************
The before_request() registered functions need to exist in the order in which they are declared. 

New before_request() can be declared anywhere as long as they exist after the load_config_map() function. Unless
otherwise indicated by the doc box on each function. 
"""


@adp_rest_api_app.before_request
def load_config_map():
    """
    Top level registered before_request() function around the use of the DynamicConfig feature. Any other functions
    that need to deal with using data brought in by this function, must be implemented below this function at minimum.
    :return: N/A
    """
    try:
        DynamicConfig.get_config_mapping()
    except InvalidJsonFormat as ijf:
        adp_rest_api_app.logger.error(f"Invalid JSON Format for {ijf.error_data}.")


@adp_rest_api_app.before_request
def override_app_log_level():
    """
    Overrides the Flask app logger log level.
    :return:
    """
    adp_rest_api_app.logger.setLevel(
        DynamicConfig.config_map_tuple.config_map_dict.get("logging_level", "INFO").upper())


@adp_rest_api_app.before_request
def log_service_apis_configurations():
    """
    Logs what the configured different ADP service APIs are set to.
    :return:
    """
    if DynamicConfig.get_logging_detail_level() >= 1:
        adp_rest_api_app.logger.info(f"Config Service API Configured as {adp_rest_api_app.config.get('CONFIG_SERVICE_API')}")
        adp_rest_api_app.logger.info(f"Baseline Service API Configured as {adp_rest_api_app.config.get('BASELINE_SERVICE_API')}")
        adp_rest_api_app.logger.info(f"Realtime Service API Configured as {adp_rest_api_app.config.get('REALTIME_SERVICE_API')}")


"""
************************************ END DynamicConfig before_request() SECTION ****************************************
"""