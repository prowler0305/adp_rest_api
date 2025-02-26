from marshmallow import Schema, EXCLUDE, fields
from marshmallow.validate import OneOf

from adp_rest_api.resources.base_schemas import PaginationSchema
from adp_rest_api.resources.parent_results_schema import ResultsBaseSchema


class BaselineResultSchema(ResultsBaseSchema):
    class Meta:
        ordered = True
        unknown = EXCLUDE


class BaselineResultsPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(BaselineResultSchema))
