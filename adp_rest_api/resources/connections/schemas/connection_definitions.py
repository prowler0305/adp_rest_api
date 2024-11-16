from marshmallow import EXCLUDE, Schema, fields
from marshmallow.validate import OneOf

from adp_rest_api.app_helpers.custom_fields import ResponseJSON
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema


class ConnectionDefinitionSchema(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
