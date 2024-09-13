from marshmallow import Schema, EXCLUDE, fields
from marshmallow.validate import OneOf

from adp_rest_api.app_helpers.custom_fields import ResponseJSON
from adp_rest_api.models import DetectionDefinition
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema
from adp_rest_api.resources.methodology_type.schemas.methodology_type import BaselineMethodologyTypeSchemaBase, \
    RealtimeMethodologyTypeSchemaBase, BaselineMethodologyTypeInternalSchema, RealtimeMethodologyTypeInternalSchema


class DetectionDefinitionSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    detection_id = fields.Integer()
    detection_name = fields.String()
    detection_name_regex = fields.String(load_only=True)
    baseline_methodology_id = fields.Integer(dump_only=True)
    baseline_conn_id = fields.Integer(dump_only=True)
    realtime_methodology_id = fields.Integer(dump_only=True)
    realtime_conn_id = fields.Integer(dump_only=True)
#    baseline_last_run_utc = fields.DateTime(format='%Y-%m-%d %H:%M:%S')
#    realtime_last_run_utc = fields.DateTime(format='%Y-%m-%d %H:%M:%S')
    baseline_parameters_json = ResponseJSON(dump_only=True)
    realtime_parameters_json = ResponseJSON(dump_only=True)
    baseline_time_agg_json = ResponseJSON(dump_only=True)
    realtime_time_agg_json = ResponseJSON(dump_only=True)
#    baseline_start_time = fields.DateTime(format='%Y-%m-%d %H:%M:%S')
#    baseline_frequency_interval = fields.String(dump_only=True)
#    baseline_run_interval = fields.String(dump_only=True)
#    baseline_start_delay_seconds = fields.Integer(dump_only=True)
#    realtime_start_time = fields.DateTime(format='%Y-%m-%d %H:%M:%S')
#    realtime_frequency_interval = fields.String(dump_only=True)
#    realtime_run_interval = fields.String(dump_only=True)
#    realtime_start_delay_seconds = fields.Integer(dump_only=True)
    owner_email_addr = fields.Email(dump_only=True)
    rec_create_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    last_update_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    conn_settings_json = ResponseJSON(dump_only=True)
    time_agg_json = ResponseJSON(dump_only=True)


class DetectionDefinitionVerboseSchema(DetectionDefinitionSchemaBase):
    baseline_methodology_type_detail = fields.Nested(BaselineMethodologyTypeSchemaBase)
    realtime_methodology_type_detail = fields.Nested(RealtimeMethodologyTypeSchemaBase)


class DetectionDefinitionInternalSchema(DetectionDefinitionSchemaBase):
    baseline_methodology_type_detail = fields.Nested(BaselineMethodologyTypeInternalSchema)
    realtime_methodology_type_detail = fields.Nested(RealtimeMethodologyTypeInternalSchema)


class SingleQueryDetectionDefinitionSchema(CommonRequestParamsSchema, Schema):
    detection_id = fields.Integer(required=True, validate=OneOf(
        choices=[detection_results.detection_id for detection_results in
                 DetectionDefinition.query.with_entities(DetectionDefinition.detection_id).distinct().all()]))


class DetectionDefinitionPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(DetectionDefinitionSchemaBase))


class DetectionDefinitionVerbosePaginationSchema(PaginationSchema):
    # setattr(DetectionDefinitionSchemaBase, "methodology_type_detail", fields.Nested(MethodologyTypeSchemaBase))
    items = fields.List(fields.Nested(DetectionDefinitionVerboseSchema))


class DetectionDefinitionInternalPaginationSchema(PaginationSchema):
    # setattr(DetectionDefinitionSchemaBase, "methodology_type_detail", fields.Nested(MethodologyTypeSchemaBase))
    items = fields.List(fields.Nested(DetectionDefinitionInternalSchema))

