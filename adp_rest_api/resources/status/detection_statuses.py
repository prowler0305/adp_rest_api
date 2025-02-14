import copy
import json
from collections import namedtuple

from flask import current_app as adp_rest_api, request
from flask_restful import Resource


from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.resources.status.schemas.detection_status import DetectionStatusesSchema, DetectionStatusPaginationSchema
from adp_rest_api.services.api_service import ApiServices
from dynamic_config import DynamicConfig


class DetectionDefinitionStatuses(Resource):
    """
    Contains method to retrieve multiple Statuses
    """
    def __init__(self):
        self.api_service = ApiServices()
        self.api_endpoint = f"{adp_rest_api.config.get('CONFIG_SERVICE_API')}/statuses"

    @conditional_marshal(return_schema=DetectionStatusPaginationSchema())
    def get(self) -> namedtuple:
        """
        Retrieve the detection statuses filtered by any supported filtering criteria. No criteria results in no filtering..
        :return: Response object with all allowed mapped fields by the output schema.
        """
        input_params = DetectionStatusesSchema().load(request.args)
        if DynamicConfig.get_logging_detail_level() >= 3:
            adp_rest_api.logger.info(f"request.args: {request.args}\ninput_params: {json.dumps(input_params, indent=2)}")
        detection_statuses_result = self.api_service.get_data(
            url=f"{self.api_endpoint}",
            query_args=input_params)
        if not detection_statuses_result.return_code and detection_statuses_result.api_resp is None:
            raise InternalServerError
        return detection_statuses_result
