import json
from collections import namedtuple

from flask_restful import Resource
from flask import current_app as adp_rest_api, Response, request, jsonify, make_response

from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.connections.schemas.connection_types import ConnectionTypePaginationSchema, ConnectionTypesSchema
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.services.api_service import ApiServices
from dynamic_config import DynamicConfig


class ConnTypes(Resource):
    def __init__(self):
        self.api_service = ApiServices()
        self.connection_type_endpoint = f"{adp_rest_api.config.get('CONFIG_SERVICE_API')}/connection_types"

    @conditional_marshal(return_schema=ConnectionTypePaginationSchema())
    def get(self) -> namedtuple:
        """
        Return the information about one or more connection type definitions identified by filter criteria.

        :return: Resp object with all allowed mapped fields by the output schema.
        """
        schema = ConnectionTypesSchema()
        request_params = schema.load(data=request.args)
        if DynamicConfig.get_logging_detail_level() >= 1:
            adp_rest_api.logger.info(f"Request parameters sent in before schema load | {json.dumps(request.args, indent=2)}")
            adp_rest_api.logger.info(f"{schema.__class__.__name__} | {json.dumps(request_params, indent=2)}")

        connection_types_result = self.api_service.get_data(url=f"{self.connection_type_endpoint}",
                                                            query_args=request_params)

        if not connection_types_result.return_code and connection_types_result.api_resp is None:
            raise InternalServerError
        return connection_types_result
