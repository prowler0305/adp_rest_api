from flask_restful import Api

from adp_rest_api.resources.errors import errors

adp_rest_api_api = Api(prefix="/api/v1", errors=errors)
from adp_rest_api.resources.detected_results.detected_results import DetectedResults
from adp_rest_api.resources.baseline_results.baseline_result import BaselineResult
from adp_rest_api.resources.connections.connection_def import ConnDef
adp_rest_api_api.add_resource(DetectedResults, "/results", methods=["GET"])
adp_rest_api_api.add_resource(ConnDef, "/connection", methods=["GET"])
adp_rest_api_api.add_resource(BaselineResult, "/results/baseline", methods=["GET"])
