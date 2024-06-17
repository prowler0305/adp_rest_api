from flask_restful import Api
from adp_rest_api.resources.errors import errors

adp_rest_api_api = Api(prefix="/api/v1", errors=errors)
from adp_rest_api.resources.detected_results.detected_results import DetectedResults
adp_rest_api_api.add_resource(DetectedResults, "/results", methods=["GET"])
