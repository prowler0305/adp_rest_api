from marshmallow import fields, Schema, INCLUDE, EXCLUDE

from adp_rest_api.app_helpers.custom_fields import ResponseJSON
from adp_rest_api.resources.base_schemas import PaginationSchema
from adp_rest_api.resources.detected_results.schemas.detected_results import DetectedResultsSchema
from adp_rest_api.resources.parent_results_schema import ResultsBaseSchema


class AnomalousResultsSchema(DetectedResultsSchema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    realtime_transition_date = fields.String(dump_only=True)


class AnomalousResultsPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(AnomalousResultsSchema))
