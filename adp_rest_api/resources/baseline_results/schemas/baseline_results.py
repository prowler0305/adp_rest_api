from marshmallow import Schema, EXCLUDE, fields
from marshmallow.validate import OneOf

from adp_rest_api.resources.base_schemas import PaginationSchema, CommonRequestParamsSchema


class BaselineResultsSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    baseline_transition_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)


class BaselineResultSchema(BaselineResultsSchemaBase):
    pass


class BaselineResultsPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(BaselineResultSchema))
