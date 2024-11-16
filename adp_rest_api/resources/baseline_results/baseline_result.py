from flask_restful import Resource
from flask import current_app as adp_api, Response, request, jsonify
from sqlalchemy import desc

from adp_rest_api.resources.baseline_results.schemas.baseline_results import BaselineResultSchema, BaselineResultsPaginationSchema


class BaselineResult(Resource):
    """
    Contains methods around the CRUD operations with the adp_baseline_results table.
    """
    def __init__(self):
        pass

    def get(self) -> Response:
        """
        Retrieve the baseline results for a specifically identified detection ID.
        :return: JSON object of fields
        """
        return jsonify(dict(message="BaselineResult called successfully"))
