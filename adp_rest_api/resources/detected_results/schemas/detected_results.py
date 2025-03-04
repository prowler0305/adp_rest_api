from marshmallow import fields, Schema, INCLUDE, EXCLUDE
from marshmallow.validate import OneOf

from adp_rest_api.constants import TIME_AGG_CHOICES
from adp_rest_api.resources.base_schemas import PaginationSchema
from adp_rest_api.resources.parent_results_schema import ResultsBaseSchema


class DetectedResultsSchema(ResultsBaseSchema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    anomalies_only = fields.Boolean(load_only=True)
    time_aggregation = fields.String(validate=OneOf(choices=TIME_AGG_CHOICES))


class DetectedResultsPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(DetectedResultsSchema))
