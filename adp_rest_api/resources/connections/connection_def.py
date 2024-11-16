from flask_restful import Resource
from flask import current_app as adp_api, Response, request, jsonify
from adp_rest_api.resources.connections.schemas.connection_definitions import ConnectionDefinitionSchema


class ConnDef(Resource):
    """
    Resource class for CRUD operations against a single connection definition via the conn_id field/column
    """

    def __init__(self):
        pass

    def get(self) -> Response:
        """
        Return the information about a specifically identified connection_definition ID.

        :return: namedtuple with fields expected by the `decorators`: @conditional_marshal
        """
        return jsonify(dict(message="ConnDef called successfully"))
