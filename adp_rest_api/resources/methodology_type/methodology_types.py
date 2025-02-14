import json
from collections import namedtuple

from flask_restful import Resource
from flask import current_app as adp_api, Response, request, jsonify

from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.resources.methodology_type.schemas.methodology_type import MethodologyTypesPaginationSchema, \
    MultipleMethodologyTypesSchema, MultipleMethodologyTypesPathSchema
from adp_rest_api.services.api_service import ApiServices
from dynamic_config import DynamicConfig


class MethodologyTypes(Resource):
    def __init__(self):
        self.api_service = ApiServices()

    @conditional_marshal(return_schema=MethodologyTypesPaginationSchema())
    def get(self, runtype: str) -> namedtuple:
        """
        Return the information about one or more baseline or realtime methodology type definitions identified by filter
        criteria.

        :return: Response object with all allowed mapped fields by the output schema.
        """
        # First load is to make sure the `runtype` path parameter is provided and a valid option.
        path_params = MultipleMethodologyTypesPathSchema().load(data=request.view_args)
        schema = MultipleMethodologyTypesSchema()
        request_params = schema.load(data=request.args)
        if DynamicConfig.get_logging_detail_level() >= 1:
            adp_api.logger.info(f"Request parameters sent in before schema load | {json.dumps(request.args, indent=2)}")
            adp_api.logger.info(f"{schema.__class__.__name__} | {json.dumps(request_params, indent=2)}")

        methodology_result = self.api_service.get_data(url=f"{adp_api.config.get('CONFIG_SERVICE_API')}/{runtype}_methodologies",
                                                       query_args=request_params)
        if not methodology_result.return_code and methodology_result.api_resp is None:
            raise InternalServerError
        return methodology_result
