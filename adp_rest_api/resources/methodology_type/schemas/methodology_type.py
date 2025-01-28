from marshmallow import Schema, EXCLUDE, fields
from marshmallow.validate import OneOf

from adp_rest_api.app_helpers.custom_fields import ResponseJSON
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema


class MethodologyTypeSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE


class SingleMethodologyTypeSchema(MethodologyTypeSchemaBase):
    pass


class MethodologyTypeSchema(MethodologyTypeSchemaBase):
    pass


class MethodologyTypesPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(MethodologyTypeSchemaBase))
