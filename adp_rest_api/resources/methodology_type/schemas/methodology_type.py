from marshmallow import Schema, EXCLUDE, fields
from marshmallow.validate import OneOf

from adp_rest_api.app_helpers.custom_fields import ResponseJSON
from adp_rest_api.models import BaselineMethodologyType
from adp_rest_api.models import RealtimeMethodologyType
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema


class MethodologyTypeSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    methodology_id = fields.Integer(load_only=True)
    methodology_name = fields.String()
    methodology_name_regex = fields.String(load_only=True)
    methodology_status = fields.String()
    methodology_json = ResponseJSON(dump_only=True)
    owner_email_addr = fields.String(dump_only=True)
    supported_by_email_addr = fields.String(dump_only=True)
    update_by_email_addr = fields.String(dump_only=True)
    methodology_notes = fields.String(dump_only=True)
    rec_create_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    last_update_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)


class BaselineMethodologyTypeSchemaBase(MethodologyTypeSchemaBase):
    baseline_methodology_id = fields.Integer


class RealtimeMethodologyTypeSchemaBase(MethodologyTypeSchemaBase):
    realtime_methodology_id = fields.Integer


class SingleBaselineMethodologyTypeSchema(BaselineMethodologyTypeSchemaBase):
    methodology_id = fields.Integer(required=True, validate=OneOf(
        choices=[methodology_results.baseline_methodology_id for methodology_results in
                 BaselineMethodologyType.query.with_entities(BaselineMethodologyType.baseline_methodology_id).distinct().all()]))


class BaselineMethodologyTypeInternalSchema(SingleBaselineMethodologyTypeSchema):
    methodology_template = fields.String(dump_only=True)


class BaselineMethodologyTypesPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(BaselineMethodologyTypeSchemaBase))


class BaselineMethodologyTypeInternalPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(BaselineMethodologyTypeInternalSchema))


class SingleRealtimeMethodologyTypeSchema(RealtimeMethodologyTypeSchemaBase):
    realtime_methodology_id = fields.Integer(required=True, validate=OneOf(
        choices=[methodology_results.realtime_methodology_id for methodology_results in
                 RealtimeMethodologyType.query.with_entities(RealtimeMethodologyType.realtime_methodology_id).distinct().all()]))


class RealtimeMethodologyTypeInternalSchema(SingleRealtimeMethodologyTypeSchema):
    methodology_template = fields.String(dump_only=True)


class RealtimeMethodologyTypesPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(MethodologyTypeSchemaBase))


class RealtimeMethodologyTypeInternalPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(RealtimeMethodologyTypeInternalSchema))