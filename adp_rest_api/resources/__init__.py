from flask_restful import Api
from adp_rest_api.resources.errors import errors

adp_rest_api = Api(prefix="/api/v1", errors=errors)
from adp_rest_api.resources.detected_results.detected_results import DetectedResults
from adp_rest_api.resources.anomalous_results.anomalous_results import AnomalousResults
from adp_rest_api.resources.baseline_results.baseline_result import BaselineResult
from adp_rest_api.resources.connections.connection_defs import ConnectionDefinitions
from adp_rest_api.resources.connections.connection_def import SingleConnectionDefinition
from adp_rest_api.resources.connections.connection_type import ConnType
from adp_rest_api.resources.connections.connection_types import ConnTypes
from adp_rest_api.resources.methodology_type.methodology_type import SingleMethodologyType
from adp_rest_api.resources.detection_definition.detection_definition import SingleDetectionDefinition, DetectionDefinitions
from adp_rest_api.resources.partitioning.partition_policies import AllPartitionPolicies
from adp_rest_api.resources.partitioning.partition_policy import SinglePartitionPolicy
from adp_rest_api.resources.methodology_type.methodology_types import MethodologyTypes
from adp_rest_api.resources.status.detection_status import DetectionDefinitionStatus
from adp_rest_api.resources.status.detection_statuses import DetectionDefinitionStatuses


adp_rest_api.add_resource(DetectedResults, "/results", methods=["GET"])
adp_rest_api.add_resource(AnomalousResults, "/anomalous/results", methods=["GET"])
adp_rest_api.add_resource(SingleConnectionDefinition, "/connection/<int:conn_id>", methods=["GET"])
adp_rest_api.add_resource(ConnectionDefinitions, "/connections", methods=["GET"])
adp_rest_api.add_resource(ConnType, "/connection_type/<int:conn_type_id>", methods=["GET"])
adp_rest_api.add_resource(ConnTypes, "/connection_types", methods=["GET"])
adp_rest_api.add_resource(BaselineResult, "/baseline/results", methods=["GET"])
adp_rest_api.add_resource(MethodologyTypes, "/methodologies/<string:runtype>", methods=["GET"])
adp_rest_api.add_resource(SingleMethodologyType, "/methodology/<string:runtype>/<int:methodology_id>", methods=["GET"])
adp_rest_api.add_resource(SingleDetectionDefinition, "/detection/<int:detection_id>", methods=["GET"])
adp_rest_api.add_resource(DetectionDefinitions, "/detections", methods=["GET"])
adp_rest_api.add_resource(AllPartitionPolicies, "/partition_policies", methods=["GET"])
adp_rest_api.add_resource(SinglePartitionPolicy, "/partition_policy/<int:partition_policy_id>", methods=["GET"])
adp_rest_api.add_resource(DetectionDefinitionStatus, "/status/<string:detection_status>", methods=["GET"])
adp_rest_api.add_resource(DetectionDefinitionStatuses, "/statuses", methods=["GET"])