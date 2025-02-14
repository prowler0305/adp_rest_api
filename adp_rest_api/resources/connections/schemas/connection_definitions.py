from marshmallow import EXCLUDE, Schema, fields, validate, validates
from marshmallow.validate import OneOf

from adp_rest_api.app_helpers import custom_fields
from adp_rest_api.app_helpers.custom_fields import ResponseJSON
from adp_rest_api.constants import DATETIME_FORMAT
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema
from adp_rest_api.resources.connections.schemas.connection_types import ConnectionTypeSchemaBase


class ConnectionDefinitionSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE

    conn_id = fields.Integer()
    connection_name = fields.String()
    connection_name_regex = fields.String(load_only=True)
    conn_type_id = fields.Integer(dump_only=True)
    conn_status = fields.String()
    owner_email_addr = fields.String(dump_only=True)
    supported_by_email_addr = fields.String(dump_only=True)
    runerr_alert_email_addr = fields.String(dump_only=True)
    connection_parameters_json = fields.String(dump_only=True)
    parameters_regex = fields.String(load_only=True)
    connection_notes = fields.String(dump_only=True)
    rec_create_date = fields.String(dump_only=True)
    last_update_date = fields.String(dump_only=True)
    update_by_email_addr = fields.String(dump_only=True)
    connection_type = fields.Nested(ConnectionTypeSchemaBase)


class ConnectionDefinitionPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(ConnectionDefinitionSchemaBase))


class SingleConnectionDefSchema(CommonRequestParamsSchema, Schema):
    """
    This schema should never be altered to change anything about the existing field(s) or add new schema fields as this
    class is inherited by other classes below. It provides as a a consistent schema where the only field needed is
    is required and uses a OneOf() validator against the list of IDs currently in the table.

    If a new schema is being created that fits the above mentioned needs only then this class can be inherited from. If
    changes to existing field parameters or additionally fields are needed then a new Schema class should be defined.
    """
    conn_id = fields.Integer(load_only=True)


class ConnectionDefsSchema(ConnectionDefinitionSchemaBase):
    conn_id = fields.String(load_only=True)
