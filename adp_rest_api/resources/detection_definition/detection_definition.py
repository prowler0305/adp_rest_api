from flask import Response, jsonify, current_app as adp_rest_api, request
from flask_restful import Resource
from marshmallow import Schema
from adp_rest_api.resources.detection_definition.schemas.detection_definition import SingleQueryDetectionDefinitionSchema, DetectionDefinitionPaginationSchema


class DetectionDefinition(Resource):
    """
    Contains method to retrieve a single ADP Detection Definition via the detection_id.
    """
    def __init__(self):
        pass

    def get(self) -> Response:
        """
        Retrieve an ADP Detection Definition by the primary key (detection_id).
        return: JSON object of fields
        """
        return jsonify(dict(message="DetectionDefinition called successfully"))
