from marshmallow import Schema, EXCLUDE, fields
from marshmallow.validate import OneOf

from adp_rest_api.models import AdpBaselineResults
from adp_rest_api.resources.base_schemas import PaginationSchema
from adp_rest_api.resources.parent_results_schema import ResultsBaseSchema


class BaselineResultsSchemaBase(ResultsBaseSchema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    baseline_transition_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)


class BaselineResultSchema(BaselineResultsSchemaBase):
    detection_id = fields.Integer(required=True, validate=OneOf(
        choices=[baseline_results.detection_id for baseline_results in
                 AdpBaselineResults.query.with_entities(AdpBaselineResults.detection_id).distinct().all()]))


class BaselineResultsPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(BaselineResultSchema))
