import json

from flask_restful import Resource
from flask import current_app as adp_rest_api, Response, request, jsonify

from adp_rest_api.resources.baseline_results.schemas.baseline_results import BaselineResultSchema, BaselineResultsPaginationSchema
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.services.api_service import ApiServices
from dynamic_config import DynamicConfig


class BaselineResult(Resource):
    """
    Contains methods around the CRUD operations with the adp_baseline_results table.
    """
    def __init__(self):
        self.api_service = ApiServices()
        self.baseline_service_results_endpoint = f"{adp_rest_api.config.get('BASELINE_SERVICE_API')}/results/baseline"

    def get(self) -> Response:
        """
        Retrieve the baseline results for the filter criteria arguments provided.
        :return: JSON object of fields
        """
        schema = BaselineResultSchema()
        request_params = schema.load(data=request.args)
        if DynamicConfig.get_logging_detail_level() >= 1:
            adp_rest_api.logger.info(f"Request Parameters sent in before schema load | {json.dumps(request.args, indent=2)}")
            adp_rest_api.logger.info(f"BaselineResultSchema | {request_params}")

        baseline_results = self.api_service.get_data(url=self.baseline_service_results_endpoint, query_args=request_params)
        if not baseline_results.return_code:
            raise InternalServerError

        return jsonify(BaselineResultsPaginationSchema().dump(baseline_results.resp_dict))
