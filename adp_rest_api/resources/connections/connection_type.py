import json
from collections import namedtuple

from flask_restful import Resource
from flask import current_app as adp_rest_api, Response, request, jsonify, make_response

from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.connections.schemas.connection_types import ConnectionTypePaginationSchema, \
    ConnectionTypeSchemaBase
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.services.api_service import ApiServices
from dynamic_config import DynamicConfig


class ConnType(Resource):
    """
    Resource class for CRUD operations against a single connection type via the conn_type_id field
    """

    def __init__(self):
        self.api_service = ApiServices()
        self.connection_type_endpoint = f"{adp_rest_api.config.get('CONFIG_SERVICE_API')}/connection_type/"

    @conditional_marshal(return_schema=ConnectionTypePaginationSchema())
    def get(self, conn_type_id) -> namedtuple:
        """
        Return the information about a specifically identified connection_type ID.

        :return: Resp object with all allowed mapped fields by the output schema.
        """
        schema = ConnectionTypeSchemaBase()
        request_params = schema.load(data=request.view_args)
        connection_type_result = self.api_service.get_data(url=f"{self.connection_type_endpoint}{request_params.get('conn_type_id')}")
        if not connection_type_result.return_code and connection_type_result.api_resp is None:
            raise InternalServerError
        return connection_type_result
