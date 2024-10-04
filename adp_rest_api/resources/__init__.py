from flask_restful import Api

from adp_rest_api.resources.errors import errors
from adp_rest_api.resources.methodology_type.baseline_methodology_type import BaselineMethodology
from adp_rest_api.resources.methodology_type.realtime_methodology_type import RealtimeMethodology


from adp_rest_api.resources.detected_results.detected_results import DetectedResults
from adp_rest_api.resources.baseline_results.baseline_result import BaselineResult
from adp_rest_api.resources.connections.connection_def import ConnDef
from adp_rest_api.resources.detection_definition.detection_definition import DetectionDefinition
adp_rest_api_api = Api(prefix="/api/v1", errors=errors)

adp_rest_api_api.add_resource(DetectedResults, "/results", methods=["GET"])
adp_rest_api_api.add_resource(ConnDef, "/connection", methods=["GET"])
adp_rest_api_api.add_resource(BaselineResult, "/results/baseline", methods=["GET"])
adp_rest_api_api.add_resource(BaselineMethodology, "/baseline_methodology", methods=["GET"])
adp_rest_api_api.add_resource(RealtimeMethodology, "/realtime_methodology", methods=["GET"])
adp_rest_api_api.add_resource(DetectionDefinition, "/detection", methods=["GET"])
adp_rest_api_api.add_resource(DetectionDetail, "/detection_detail", methods=["GET"])