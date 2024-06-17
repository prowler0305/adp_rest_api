import json
import os
from distutils.util import strtobool
from json import JSONDecodeError

from flask import current_app as platform_app
from collections import namedtuple

from adp_rest_api.exceptions import InvalidJsonFormat


class DynamicConfig(object):
    _cached_file_stamp = 0.0
    _config_file_map_dict = dict()
    _general_error_log_msg = f"Exception occurred in the DynamicConfig() class. See below exception for details."
    _contact_team_msg = "Please submit issue to SA3 Core Automation Team"
    config_map_tuple = None

    @classmethod
    def get_config_mapping(cls) -> namedtuple:
        """
        Reads in the JSON data contents of a ConfigMap object used by the application and makes it available
        to all modules of this package via the class attribute dictionary.

        Deployment Note:
        The modified timestamp on the file is monitored by this function in order to detect when the file changes. This
         is so unnecessary reads are not needed, while providing a dynamic mechanism that is usable across runtime
         environments.

         Specifically in the OCP (Openshift Container Environment) Platform where this data is contained in a
         ConfigMap object in which when changed is updated in the applications mounting path without having to redeploy
         the application container.

         This allows the application to maintain a high level of availability while still allowing maintenance and
         support to be done with minimal impact
        :return: namedtuple with
                    * Return code (True/False)
                    * Latest revision of configmap file as a dictionary if successful otherwise empty dict()
                    * Error Message (str) - if a failure occurred, otherwise None.

        """
        config_map_resp = namedtuple("DynamicConfigMap", ['return_code', 'config_map_dict'])
        try:
            file_modified_tuple = cls.file_modified(platform_app.config.get('ADP_PLATFORM_CONFIG_FILE'),
                                                    cls._cached_file_stamp)
        except TypeError:
            err_msg = " Internal Server problem. Settings variable 'ADP_PLATFORM_CONFIG_FILE' is not set. " \
                      "Check if environment variable 'adp_platform_config_file' is defined correctly." \
                      "{}".format(cls._contact_team_msg)
            platform_app.logger.exception(f"{cls._general_error_log_msg}{err_msg}")
            cls.config_map_tuple = config_map_resp(return_code=False, config_map_dict=dict())
            return
        except FileNotFoundError:
            err_msg = "Internal Server problem. KPI Platform Config file is not found. {}".format(cls._contact_team_msg)
            platform_app.logger.exception(f"{cls._general_error_log_msg}{err_msg}")
            cls.config_map_tuple = config_map_resp(return_code=False, config_map_dict=dict())
            return

        if file_modified_tuple.modified_rc:
            cls._cached_file_stamp = file_modified_tuple.current_timestamp
            with open(platform_app.config.get("KPI_PLATFORM_CONFIG_FILE")) as kpi_plat_config_fh:
                try:
                    cls._config_file_map_dict = json.load(kpi_plat_config_fh)
                except JSONDecodeError:
                    platform_app.logger.exception(
                        f"Contents of file '{platform_app.config.get('KPI_PLATFORM_CONFIG_FILE')}' is not valid JSON")
                    cls.config_map_tuple = config_map_resp(return_code=False, config_map_dict=dict())
                    raise InvalidJsonFormat(error_data="kpi_platform_config_file")

        if strtobool(cls._config_file_map_dict.get("config_debug", "False")):
            platform_app.logger.info(json.dumps(cls._config_file_map_dict, indent=2))

        cls.config_map_tuple = config_map_resp(return_code=True, config_map_dict=cls._config_file_map_dict)

    @classmethod
    def file_modified(cls, file_path: str, last_modified: float = 0.0) -> namedtuple:
        """
        Look at the modified timestamp for a given file, give `file_path` and compare it against the `last_modified`
        timestamp to determine if file has been modified.

        :param last_modified: Previous timestamp to compare current against. Defaults to 0
        :param file_path: absolute path to file.
        :return: namedtuple(modified_rc(bool), current_timestamp(float)) in which in either case current_timestamp will
        be returned which represents the current modified time (float) in total seconds
        """
        modified_tuple = namedtuple("FileModified", ['modified_rc', 'current_timestamp'])
        current_timestamp = os.stat(file_path).st_mtime
        if current_timestamp == last_modified:
            return modified_tuple(False, current_timestamp)
        else:
            return modified_tuple(True, current_timestamp)
