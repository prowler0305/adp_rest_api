from flask_restful import Resource
from flask import current_app as adp_api, Response, request, jsonify

from adp_rest_api import db
from adp_rest_api.models import RealtimeMethodologyType
from adp_rest_api.resources.methodology_type.schemas.methodology_type import SingleRealtimeMethodologyTypeSchema, \
    RealtimeMethodologyTypeInternalPaginationSchema, RealtimeMethodologyTypesPaginationSchema


class RealtimeMethodology(Resource):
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
        schema = SingleRealtimeMethodologyTypeSchema()
        request_params = schema.load(data=request.args)
        results = db.session.query(RealtimeMethodologyType).filter_by(realtime_methodology_id=request_params.get("methodology_id")).paginate()
        if request_params.get("internal_only"):
            return jsonify(RealtimeMethodologyTypeInternalPaginationSchema().dump(results))
        return jsonify(RealtimeMethodologyTypesPaginationSchema().dump(results))
