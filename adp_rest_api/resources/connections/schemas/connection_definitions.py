from marshmallow import EXCLUDE, Schema, fields
from marshmallow.validate import OneOf

from adp_rest_api.app_helpers.custom_fields import ResponseJSON
from adp_rest_api.models import ConnectionDefinition
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema


class ConnectionTypeSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE

    conn_type_id = fields.Integer,
    conn_type_name = fields.String,
    conn_type_status = fields.String,
    driver = fields.String,
    url_template = fields.String,
    conn_variable_list = fields.String,
    owner_email_addr = fields.String,
    supported_by_email_addr = fields.String,
    updated_by_email_addr = fields.String,
    conn_type_notes = fields.String,
    rec_create_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S'),
    last_update_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S'),
    conn_type_parameters_json = ResponseJSON(dump_only=True)


class ConnectionDefinitionSchema(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE

    conn_id = fields.Integer(required=True, validate=OneOf(
        choices=[connection_def.conn_id for connection_def in ConnectionDefinition.query.all()]))
    connection_name = fields.String()
    conn_type_id = fields.Integer(dump_only=True)
    conn_status = fields.String(dump_only=True)
    host = fields.String(dump_only=True)
    port = fields.String(dump_only=True)
    service = fields.String(dump_only=True)
    schema = fields.String(dump_only=True)
    realm = fields.String(dump_only=True)
    fqdn = fields.String(dump_only=True)
    principal = fields.String(dump_only=True)
    keytab_env = fields.String(dump_only=True)
    keytab_path_env = fields.String(dump_only=True)
    user_env = fields.String(dump_only=True)
    pass_env = fields.String(dump_only=True)
    topiclist = fields.String(dump_only=True)
    owner_email_addr = fields.String(dump_only=True)
    supported_by_email_addr = fields.String(dump_only=True)
    runerr_alert_email_addr = fields.String(dump_only=True)
    connection_parameters_json = ResponseJSON(dump_only=True)
    connection_notes = fields.String(dump_only=True)
    conn_settings_json = ResponseJSON(dump_only=True)
    rec_create_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    last_update_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    update_by_email_addr = fields.String(dump_only=True)
    connection_type = fields.Nested(ConnectionTypeSchemaBase)


