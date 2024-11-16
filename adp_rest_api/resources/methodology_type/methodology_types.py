from flask_restful import Resource
from flask import current_app as adp_api, Response, request, jsonify
from adp_rest_api.resources.methodology_type.schemas.methodology_type import MethodologyTypeSchema, MethodologyTypesPaginationSchema


class MethodologyTypes(Resource):
    """
    Contains methods around the CRUD operations with the adp_methodology_type table.
    """
    def __init__(self):
        pass

    def get(self) -> Response:
        """
        Retrieve the methodology_type(s) identified by the filter criteria.
        :return: JSON object of fields
        """
        return jsonify(dict(message="MethodologyTypes called successfully"))
