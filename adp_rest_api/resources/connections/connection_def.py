"""
adp_rest_api/resources/connections/connection_def.py

This module defines RESTful resources for managing connection definitions
in the ADP REST API. It provides CRUD operations for single connection
definitions, leveraging Flask-RESTful and custom marshaling decorators.

Classes:
    SingleConnectionDefinition: Resource for CRUD operations on a single connection definition.
"""

from collections import namedtuple

from flask_restful import Resource
from flask import current_app as adp_rest_api, request
from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.connections.schemas.connection_definitions import (
    ConnectionDefinitionPaginationSchema,
    SingleConnectionDefSchema,
)
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.services.api_service import ApiServices


class SingleConnectionDefinition(Resource):
    """
    Resource class for CRUD operations against a single connection definition via the conn_id field/column.

    Methods
    -------
    get(conn_id: int) -> namedtuple
        Retrieve the connection definition identified by the primary key (conn_id).
    """

    def __init__(self):
        """
        Initialize the SingleConnectionDefinition resource.

        Sets up the API service and endpoint URL for connection definitions.
        """
        self.api_service = ApiServices()
        self.connection_type_endpoint = f"{adp_rest_api.config.get('CONFIG_SERVICE_API')}/connection"

    @conditional_marshal(return_schema=ConnectionDefinitionPaginationSchema())
    def get(self, conn_id: int) -> namedtuple:
        """
        Retrieve the connection definition identified by the primary key (conn_id).

        Parameters
        ----------
        conn_id : int
            The primary key of the connection definition to retrieve.

        Returns
        -------
        namedtuple
            Response object with all allowed mapped fields by the output schema.

        Raises
        ------
        InternalServerError
            If the API service returns no result or an error occurs.
        """
        input_params = SingleConnectionDefSchema().load(request.view_args)
        connection_def_result = self.api_service.get_data(
            url=f"{self.connection_type_endpoint}/{input_params.get('conn_id')}")
        if not connection_def_result.return_code and connection_def_result.api_resp is None:
            raise InternalServerError
        return connection_def_result