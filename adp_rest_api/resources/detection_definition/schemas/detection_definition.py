from marshmallow import Schema, EXCLUDE, fields
from marshmallow.validate import OneOf

from adp_rest_api.app_helpers.custom_fields import ResponseJSON
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema
from adp_rest_api.resources.methodology_type.schemas.methodology_type import MethodologyTypeSchemaBase


class DetectionDefinitionSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE


class DetectionDefinitionVerboseSchema(DetectionDefinitionSchemaBase):
    pass


class SingleQueryDetectionDefinitionSchema(CommonRequestParamsSchema, Schema):
    pass


class DetectionDefinitionPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(DetectionDefinitionSchemaBase))
