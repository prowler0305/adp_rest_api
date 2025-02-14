import copy
import json
from collections import namedtuple

from flask import Response, jsonify, current_app as adp_rest_api, request
from flask_restful import Resource

from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.resources.status.schemas.detection_status import DetectionStatusSchemaBase, \
    DetectionStatusPaginationSchema

from adp_rest_api.services.api_service import ApiServices
from dynamic_config import DynamicConfig


class DetectionDefinitionStatus(Resource):
    """
    Contains method to retrieve a single ADP Detection Definition via the detection_id.
    """
    def __init__(self):
        self.api_service = ApiServices()
        self.connection_type_endpoint = f"{adp_rest_api.config.get('CONFIG_SERVICE_API')}/status"

    @conditional_marshal(return_schema=DetectionStatusPaginationSchema())
    def get(self, detection_status: str) -> namedtuple:
        """
        Retrieve the methodology_type identified by the primary key (methodology_id).
        :return: Response object with all allowed mapped fields by the output schema.
        """
        input_params = DetectionStatusSchemaBase().load(request.view_args)
        if DynamicConfig.get_logging_detail_level() >= 3:
            adp_rest_api.logger.info(f"request.view_args: {request.view_args}\ninput_params: {json.dumps(input_params, indent=2)}")
        detection_status_result = self.api_service.get_data(
            url=f"{self.connection_type_endpoint}/{input_params.get('detection_status')}")
        if not detection_status_result.return_code and detection_status_result.api_resp is None:
            raise InternalServerError
        return detection_status_result    

