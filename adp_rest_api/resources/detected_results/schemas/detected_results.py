from marshmallow import fields, Schema, INCLUDE, EXCLUDE

from adp_rest_api.resources.base_schemas import PaginationSchema
from adp_rest_api.resources.parent_results_schema import ResultsBaseSchema


class DetectedResultsSchema(ResultsBaseSchema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    anomalies_only = fields.Boolean(load_only=True)


class DetectedResultsPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(DetectedResultsSchema))
