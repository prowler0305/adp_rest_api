from flask_restful import Resource
from flask import current_app as adp_api, Response, request, jsonify

from adp_rest_api import db
from adp_rest_api.models import AdpMethodologyType
from adp_rest_api.resources.methodology_type.schemas.methodology_type import SingleMethodologyTypeSchema, MethodologyTypesPaginationSchema


class MethodologyType(Resource):
    """
    Contains methods around the CRUD operations with the adp_methodology_type table.
    """
    def __init__(self):
        pass

    def get(self) -> Response:
        """
        Retrieve the methodology_type identified by the primary key (methodology_id.
        :return: JSON object of fields
        """
        schema = SingleMethodologyTypeSchema()
        request_params = schema.load(data=request.args)
        results = db.session.query(AdpMethodologyType).filter_by(methodology_id=request_params.get("methodology_id")).paginate()
        return jsonify(MethodologyTypesPaginationSchema().dump(results))
