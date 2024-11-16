import json

from flask import Response, jsonify, current_app as adp_rest_api, request
from flask_restful import Resource
from sqlalchemy import desc

from adp_rest_api.resources.detected_results.schemas.detected_results import DetectedResultsSchema, DetectedResultsPaginationSchema


class DetectedResults(Resource):
    """
    Contains methods around interacting with the anomaly detected results table.
    """
    def __init__(self):
        pass

    def get(self) -> Response:
        """
        Retrieve a Detected anomaly result by the primary key (id).
        return: JSON object of fields
        """
        return jsonify(dict(message="DetectedResults returning"))
