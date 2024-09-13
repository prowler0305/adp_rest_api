import copy
import json

from flask import Response, jsonify, current_app as adp_rest_api, request
from flask_restful import Resource
from marshmallow import Schema
from sqlalchemy import desc

from adp_rest_api.models import db, DetectionDefinition
from adp_rest_api.resources.detection_definition.schemas.detection_definition import \
    SingleQueryDetectionDefinitionSchema, DetectionDefinitionPaginationSchema, DetectionDefinitionVerbosePaginationSchema, DetectionDefinitionInternalPaginationSchema
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema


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
        request_params = SingleQueryDetectionDefinitionSchema().load(data=request.args)
        detection_def = db.session.query(DetectionDefinition).filter(
            DetectionDefinition.detection_id == request_params.get("detection_id")).paginate()
        if request_params.get("internal_only"):
            return jsonify(DetectionDefinitionInternalPaginationSchema().dump(detection_def))
        if request_params.get("verbose"):
            return jsonify(DetectionDefinitionVerbosePaginationSchema().dump(detection_def))
        return jsonify(DetectionDefinitionPaginationSchema().dump(detection_def))
