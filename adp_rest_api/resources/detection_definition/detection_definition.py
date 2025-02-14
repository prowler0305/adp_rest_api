import json
from collections import namedtuple

from flask import Response, jsonify, current_app as adp_rest_api, request
from flask_restful import Resource
from marshmallow import Schema

from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.detection_definition.schemas.detection_definition import DetectionDefinitionPaginationSchema, DetectionDefinitionSchemaBase, \
    DetectionDefinitionsSchema
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.services.api_service import ApiServices
from dynamic_config import DynamicConfig


class SingleDetectionDefinition(Resource):
    """
    Contains method to retrieve a single ADP Detection Definition via the detection_id.
    """
    def __init__(self):
        self.api_service = ApiServices()
        self.detection_def_endpoint = f"{adp_rest_api.config.get('CONFIG_SERVICE_API')}/detection/"

    @conditional_marshal(return_schema=DetectionDefinitionPaginationSchema())
    def get(self, detection_id) -> namedtuple:
        """
        Retrieve an ADP Detection Definition by the primary key (detection_id).
        return: Response object with all allowed mapped fields by the output schema.
        """
        schema = DetectionDefinitionSchemaBase()
        request_params = schema.load(data=request.view_args)
        detection_def_result = self.api_service.get_data(
            url=f"{self.detection_def_endpoint}{request_params.get('detection_id')}")
        if not detection_def_result.return_code and detection_def_result.api_resp is None:
            raise InternalServerError
        return detection_def_result


class DetectionDefinitions(Resource):
    """
    Retrieve one or more detection definitions
    """
    def __init__(self):
        self.api_service = ApiServices()
        self.detection_def_endpoint = f"{adp_rest_api.config.get('CONFIG_SERVICE_API')}/detections"

    @conditional_marshal(return_schema=DetectionDefinitionPaginationSchema())
    def get(self) -> namedtuple:
        """
        Return the information about one or more detection definitions identified by filter criteria.
        :return: Response object with all allowed mapped fields by the output schema
        """
        schema = DetectionDefinitionsSchema()
        request_params = schema.load(data=request.args)
        if DynamicConfig.get_logging_detail_level() >= 1:
            adp_rest_api.logger.info(f"Request parameters sent in before schema load | {json.dumps(request.args, indent=2)}")
            adp_rest_api.logger.info(f"{schema.__class__.__name__} | {json.dumps(request_params, indent=2)}")

        detection_defs_result = self.api_service.get_data(url=self.detection_def_endpoint, query_args=request_params)
        if not detection_defs_result.return_code and detection_defs_result.api_resp is None:
            raise InternalServerError
        return detection_defs_result
