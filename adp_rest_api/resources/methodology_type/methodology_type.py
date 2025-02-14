from collections import namedtuple

from flask_restful import Resource
from flask import current_app as adp_api, Response, request, jsonify

from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.resources.methodology_type.schemas.methodology_type import SingleMethodologyTypeSchema, MethodologyTypesPaginationSchema
from adp_rest_api.services.api_service import ApiServices


class SingleMethodologyType(Resource):
    def __init__(self):
        self.api_service = ApiServices()

    @conditional_marshal(return_schema=MethodologyTypesPaginationSchema())
    def get(self, runtype: str, methodology_id: int) -> namedtuple:
        """
        Retrieve the methodology_type identified by the primary key (methodology_id).
        :return: Response object with all allowed mapped fields by the output schema.
        """
        input_params = SingleMethodologyTypeSchema().load(request.view_args)
        methodology_result = self.api_service.get_data(
            url=f"{adp_api.config.get('CONFIG_SERVICE_API')}/{input_params.get('runtype')}_methodology/{input_params.get('methodology_id')}")
        if not methodology_result.return_code and methodology_result.api_resp is None:
            raise InternalServerError
        return methodology_result
