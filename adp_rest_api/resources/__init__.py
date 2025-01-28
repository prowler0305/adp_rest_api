from flask_restful import Api

from adp_rest_api.resources.errors import errors

adp_rest_api = Api(prefix="/api/v1", errors=errors)
from adp_rest_api.resources.detected_results.detected_results import DetectedResults
from adp_rest_api.resources.anomalous_results.anomalous_results import AnomalousResults
from adp_rest_api.resources.baseline_results.baseline_result import BaselineResult
from adp_rest_api.resources.connections.connection_def import ConnDef
from adp_rest_api.resources.methodology_type.methodology_types import MethodologyTypes
from adp_rest_api.resources.methodology_type.methodology_type import MethodologyType
from adp_rest_api.resources.detection_definition.detection_definition import DetectionDefinition

adp_rest_api.add_resource(DetectedResults, "/results", methods=["GET"])
adp_rest_api.add_resource(AnomalousResults, "/anomalous/results", methods=["GET"])
adp_rest_api.add_resource(ConnDef, "/connection", methods=["GET"])
adp_rest_api.add_resource(BaselineResult, "/results/baseline", methods=["GET"])
adp_rest_api.add_resource(MethodologyTypes, "/methodologies", methods=["GET"])
adp_rest_api.add_resource(MethodologyType, "/methodology", methods=["GET"])
adp_rest_api.add_resource(DetectionDefinition, "/detection", methods=["GET"])
