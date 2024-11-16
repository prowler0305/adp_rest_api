from marshmallow import fields, Schema, INCLUDE, EXCLUDE

from adp_rest_api.resources.base_schemas import PaginationSchema, CommonRequestParamsSchema


class DetectedResultsSchema(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE


class DetectedResultsPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(DetectedResultsSchema))
