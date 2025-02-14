from collections import namedtuple

from flask_restful import Resource
from flask import current_app as adp_rest_api, request

from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.connections.schemas.connection_definitions import ConnectionDefinitionPaginationSchema,  ConnectionDefsSchema
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.services.api_service import ApiServices


class ConnectionDefinitions(Resource):
    """
    Resource class for CRUD operations against a single connection definition via the conn_id field/column
    """

    def __init__(self):
        self.api_service = ApiServices()
        self.connection_type_endpoint = f"{adp_rest_api.config.get('CONFIG_SERVICE_API')}/connections"

    @conditional_marshal(return_schema=ConnectionDefinitionPaginationSchema())
    def get(self) -> namedtuple:
        """
        Retrieve the methodology_type identified by the primary key (methodology_id).
        :return: Response object with all allowed mapped fields by the output schema.
        """
        input_params = ConnectionDefsSchema().load(request.args)
        connection_defs_result = self.api_service.get_data(
            url=f"{self.connection_type_endpoint}",
            query_args=input_params)
        if not connection_defs_result.return_code and connection_defs_result.api_resp is None:
            raise InternalServerError
        return connection_defs_result
