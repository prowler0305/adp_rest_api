import json
from flask import Response, jsonify, current_app as adp_rest_api, request
from flask_restful import Resource
from sqlalchemy import desc

from adp_rest_api.resources.anomalous_results.anomalous_results_schema import AnomalousResultsSchema, \
    AnomalousResultsPaginationSchema
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.services.api_service import ApiServices
from dynamic_config import DynamicConfig


class AnomalousResults(Resource):
    """
    Contains method to retrieve detected results via the platforms Realtime API Service.
    """
    def __init__(self):
        self.api_service = ApiServices()
        self.realtime_service_results_endpoint = f"{adp_rest_api.config.get('REALTIME_SERVICE_API')}/results"

    def get(self) -> Response:
        """
        return: JSON object of fields
        """
        schema = AnomalousResultsSchema()
        request_params = schema.load(data=request.args)
        if DynamicConfig.get_logging_detail_level() >= 1:
            adp_rest_api.logger.info(f"Request parameters sent in before schema load | {json.dumps(request.args, indent=2)}")
            adp_rest_api.logger.info(f"AnomalousResultsSchema | {request_params}")
            adp_rest_api.logger.info(f"Realtime Service API configured as {adp_rest_api.config.get('REALTIME_SERVICE_API')}")

        detected_results = self.api_service.get_data(url=self.realtime_service_results_endpoint, query_args=request_params)
        if not detected_results.return_code:
            raise InternalServerError

        return jsonify(AnomalousResultsPaginationSchema().dump(detected_results.resp_dict))
