from marshmallow import EXCLUDE, Schema, fields
from marshmallow.validate import OneOf

from adp_rest_api.app_helpers import custom_fields
from adp_rest_api.constants import DATETIME_FORMAT
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema


class ConnectionTypeSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    conn_type_id = fields.Integer()
    conn_type_name = fields.String()
    conn_type_name_regex = fields.String(load_only=True)
    conn_type_status = fields.String()
    driver = fields.String(dump_only=True)
    owner_email_addr = fields.String(dump_only=True)
    supported_by_email_addr = fields.String(dump_only=True)
    update_by_email_addr = fields.String(dump_only=True)
    rec_create_date = fields.String(dump_only=True)
    last_update_date = fields.String(dump_only=True)


class ConnectionTypePaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(ConnectionTypeSchemaBase))


class ConnectionTypesSchema(ConnectionTypeSchemaBase):
    conn_type_id = fields.String()
