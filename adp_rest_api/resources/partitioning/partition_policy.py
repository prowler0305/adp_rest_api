import json
from collections import namedtuple

from flask_restful import Resource
from flask import current_app as adp_rest_api, request

from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.partitioning.schemas.partitioning_schemas import PartitioningPoliciesPaginationSchema
from adp_rest_api.resources.partitioning.schemas.partitioning_schemas import SinglePartitioningPolicySchema
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.services.api_service import ApiServices
from dynamic_config import DynamicConfig


class SinglePartitionPolicy(Resource):
    """
    Resource class for CRUD operations against a single connection definition via the conn_id field/column
    """

    def __init__(self):
        self.api_service = ApiServices()
        self.api_endpoint = f"{adp_rest_api.config.get('CONFIG_SERVICE_API')}/partition_policy"

    @conditional_marshal(return_schema=PartitioningPoliciesPaginationSchema())
    def get(self, partition_policy_id: int) -> namedtuple:
        """
        Retrieve the partition policy identified by the primary key (partition_policy_id).
        :return: Response object with all allowed mapped fields by the output schema.
        """
        input_params = SinglePartitioningPolicySchema().load(request.view_args)
        if DynamicConfig.get_logging_detail_level() >= 3:
            adp_rest_api.logger.info(f"request.view_args: {request.view_args}\ninput_params: {json.dumps(input_params, indent=2)}")
        partition_policy_result = self.api_service.get_data(
            url=f"{self.api_endpoint}/{input_params.get('partition_policy_id')}",
            query_args=input_params)
        if not partition_policy_result.return_code and partition_policy_result.api_resp is None:
            raise InternalServerError
        return partition_policy_result
