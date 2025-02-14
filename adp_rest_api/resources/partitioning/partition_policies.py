from collections import namedtuple

from flask_restful import Resource
from flask import current_app as adp_rest_api, request

from adp_rest_api.decorators import conditional_marshal
from adp_rest_api.resources.partitioning.schemas.partitioning_schemas import PartitioningPoliciesPaginationSchema
from adp_rest_api.resources.partitioning.schemas.partitioning_schemas import PartitioningPoliciesSchema
from adp_rest_api.resources.errors import InternalServerError
from adp_rest_api.services.api_service import ApiServices


class AllPartitionPolicies(Resource):
    """
    Resource class for CRUD operations against a single connection definition via the conn_id field/column
    """

    def __init__(self):
        self.api_service = ApiServices()
        self.api_endpoint = f"{adp_rest_api.config.get('CONFIG_SERVICE_API')}/partition_policies"

    @conditional_marshal(return_schema=PartitioningPoliciesPaginationSchema())
    def get(self) -> namedtuple:
        """
        Retrieve the partition policies identified by the list of partition_policy_ids  Providing no value will return all partition policies.
        :return: Response object with all allowed mapped fields by the output schema.
        """
        input_params = PartitioningPoliciesSchema().load(request.args)
        partition_policies_result = self.api_service.get_data(
            url=f"{self.api_endpoint}",
            query_args=input_params)
        if not partition_policies_result.return_code and partition_policies_result.api_resp is None:
            raise InternalServerError
        return partition_policies_result
