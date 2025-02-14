from marshmallow import Schema, EXCLUDE, fields
from marshmallow.validate import OneOf

from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema
from adp_rest_api.resources.connections.schemas.connection_definitions import ConnectionDefinitionSchemaBase
from adp_rest_api.resources.methodology_type.schemas.methodology_type import MethodologyTypeSchemaBase
from adp_rest_api.resources.status.schemas.detection_status import DetectionStatusSchemaBase


class DetectionDefinitionSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    detection_id = fields.Integer()
    detection_name = fields.String()
    detection_status = fields.String()
    detection_parameters_json = fields.String(dump_only=True)
    detection_name_regex = fields.String(load_only=True)
    baseline_parameters_json = fields.String(dump_only=True)
    baseline_time_agg_json = fields.String(dump_only=True)
    realtime_parameters_json = fields.String(dump_only=True)
    realtime_time_agg_json = fields.String(dump_only=True)
    unit_label = fields.String()
    unit_label_regex = fields.String(load_only=True)
    description = fields.String()
    description_regex = fields.String(load_only=True)
    detection_notes = fields.String()
    detection_notes_regex = fields.String(load_only=True)
    baseline_methodology_id = fields.Integer()
    baseline_conn_id = fields.Integer()
    realtime_methodology_id = fields.Integer()
    realtime_conn_id = fields.Integer()
    conn_settings_json = fields.String(dump_only=True)
    owner_email_addr = fields.String(dump_only=True)
    supported_by_email_addr = fields.String(dump_only=True)
    runerr_alert_email_addr = fields.String(dump_only=True)
    update_by_email_addr = fields.String(dump_only=True)
    rec_create_date = fields.String(dump_only=True)
    last_update_date = fields.String(dump_only=True)
    baseline_connection_def = fields.Nested(ConnectionDefinitionSchemaBase)
    realtime_connection_def = fields.Nested(ConnectionDefinitionSchemaBase)
    detection_status_detail = fields.Nested(DetectionStatusSchemaBase, dump_only=True)
    baseline_methodology_detail = fields.Nested(MethodologyTypeSchemaBase, dump_only=True)
    realtime_methodology_detail = fields.Nested(MethodologyTypeSchemaBase, dump_only=True)


class DetectionDefinitionsSchema(DetectionDefinitionSchemaBase):
    detection_id = fields.String()


class DetectionDefinitionPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(DetectionDefinitionSchemaBase))
