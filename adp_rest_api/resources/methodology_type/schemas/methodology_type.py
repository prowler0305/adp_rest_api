from marshmallow import Schema, EXCLUDE, fields
from marshmallow.validate import OneOf

from adp_rest_api.app_helpers.custom_fields import ResponseJSON
from adp_rest_api.models import AdpMethodologyType
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema


class MethodologyTypeSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    methodology_id = fields.Integer()
    methodology_name = fields.String()
    methodology_name_regex = fields.String(load_only=True)
    methodology_status = fields.String()
    methodology_baseline_query_template = fields.String(dump_only=True)
    methodology_baseline_json = ResponseJSON(dump_only=True)
    methodology_realtime_query_template = fields.String(dump_only=True)
    methodology_realtime_json = ResponseJSON(dump_only=True)
    owner_email_addr = fields.String(dump_only=True)
    supported_by_email_addr = fields.String(dump_only=True)
    update_by_email_addr = fields.String(dump_only=True)
    methodology_notes = fields.String(dump_only=True)
    rec_create_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    last_update_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)


class SingleMethodologyTypeSchema(MethodologyTypeSchemaBase):
    methodology_id = fields.Integer(required=True, validate=OneOf(
        choices=[methodology_results.methodology_id for methodology_results in
                 AdpMethodologyType.query.with_entities(AdpMethodologyType.methodology_id).distinct().all()]))


class MethodologyTypeSchema(MethodologyTypeSchemaBase):
    methodology_id = fields.Integer(validate=OneOf(
        choices=[methodology_results.methodology_id for methodology_results in
                 AdpMethodologyType.query.with_entities(AdpMethodologyType.methodology_id).distinct().all()]))


class MethodologyTypesPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(MethodologyTypeSchemaBase))
