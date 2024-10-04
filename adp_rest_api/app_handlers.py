from flask import current_app as platform_api
from marshmallow import ValidationError

from adp_rest_api.exceptions import InvalidJsonFormat
from adp_rest_api.dynamic_config import DynamicConfig
from adp_rest_api.resources.errors import InternalServerError


@platform_api.errorhandler(ValidationError)
def marshmallow_error_handler(error):
    # INFO: Should catch if the ValidationError was thrown due to other reasons using the marshmallow that isn't
    #  directly related to the schema fields validation. (e.g. request.form vs. request.get_json() throws a
    #  {'_schema': ['Invalid input type.']} error message.
    if error.data is None:
        platform_api.logger.error(f"{error.messages}")
        raise InternalServerError
    return error.messages, 400


"""
************************** Dynamic ConfigMap before_request() registered functions SECTION *****************************
The  before_request() registered functions need to exist in the order in which they are declared. 

New before_request() can be declared anywhere as long as they exist after the load_config_map() function. Unless
otherwise indicated by the doc box on each function. 
"""


@platform_api.before_request
def load_config_map():
    """
    Top level registered before_request() function around the use of the DynamicConfig feature. Any other functions
    that need to deal with using data brought in by this function, must be implemented below this function at minimum.
    :return: N/A
    """
    try:
        DynamicConfig.get_config_mapping()
    except InvalidJsonFormat as ijf:
        platform_api.logger.error(f"Invalid JSON Format for {ijf.error_data}.")


@platform_api.before_request
def override_app_log_level():
    """
    Overrides the Flask app logger log level.
    :return:
    """
    platform_api.logger.setLevel(
        DynamicConfig.config_map_tuple.config_map_dict.get("kpi_logging_level", "INFO").upper())


"""
************************************ END DynamicConfig before_request() SECTION ****************************************
"""