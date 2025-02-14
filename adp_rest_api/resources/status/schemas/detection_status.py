from marshmallow import Schema, fields,  EXCLUDE
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema


class DetectionStatusSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE

    detection_status = fields.String()
    detection_status_regex = fields.String(load_only=True)
    scheduling_parameters_json = fields.String(dump_only=True)
    data_quality_parameters_json = fields.String(dump_only=True)
    promotion_parameters_json = fields.String(dump_only=True)
    parameters_regex = fields.String(load_only=True)
    status_is_protected = fields.String(dump_only=True)
    update_by_email_addr = fields.String(dump_only=True)
    rec_create_date = fields.String(dump_only=True)
    last_update_date = fields.String(dump_only=True)


class DetectionStatusPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(DetectionStatusSchemaBase))


class DetectionStatusesSchema(DetectionStatusSchemaBase):
    detection_status = fields.String(load_only=True)

