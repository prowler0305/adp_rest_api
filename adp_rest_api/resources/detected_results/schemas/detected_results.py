from marshmallow import fields, Schema, INCLUDE, EXCLUDE

from adp_rest_api.resources.base_schemas import PaginationSchema
from adp_rest_api.resources.parent_results_schema import ResultsBaseSchema


class DetectedResultsSchema(ResultsBaseSchema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    final_anomaly = fields.Boolean(dump_only=True)
    metric_value = fields.Integer(dump_only=True)
    observation_count = fields.Integer(dump_only=True)
    published_flag = fields.Boolean(dump_only=True)
    #realtime_transition_date = fields.DateTime(dump_only=True)
    anomalies_only = fields.Boolean(load_only=True)


class DetectedResultsPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(DetectedResultsSchema))
