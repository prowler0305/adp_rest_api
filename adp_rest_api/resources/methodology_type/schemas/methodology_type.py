from flask import request
from marshmallow import Schema, EXCLUDE, fields, post_load
from marshmallow.validate import OneOf
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema, PaginationSchema


class MethodologyTypeSchemaBase(CommonRequestParamsSchema, Schema):
    class Meta:
        ordered = True
        unknown = EXCLUDE
    baseline_methodology_id = fields.Integer(dump_only=True)
    realtime_methodology_id = fields.Integer(dump_only=True)
    methodology_name = fields.String()
    methodology_name_regex = fields.String(load_only=True)
    methodology_status = fields.String()
    methodology_json = fields.String(dump_only=True)
    parameters_regex = fields.String(load_only=True)
    owner_email_addr = fields.String()
    supported_by_email_addr = fields.String()
    methodology_notes = fields.String(dump_only=True)
    rec_create_date = fields.String(dump_only=True)
    last_update_date = fields.String(dump_only=True)


class SingleMethodologyTypeSchema(MethodologyTypeSchemaBase):
    runtype = fields.String(required=True, load_only=True, validate=OneOf(choices=["baseline", "realtime"]))
    methodology_id = fields.Integer(required=True, load_only=True)


# For input params for getting multiple methodologies
class MultipleMethodologyTypesPathSchema(MethodologyTypeSchemaBase):
    runtype = fields.String(required=True, load_only=True, validate=OneOf(choices=["baseline", "realtime"]))


class MultipleMethodologyTypesSchema(MethodologyTypeSchemaBase):
    methodology_id = fields.String(load_only=True)

    @post_load
    def set_correct_methodology_id_name(self, data, **kwargs):
        data[f"{request.view_args.get('runtype')}_methodology_id"] = data.get("methodology_id")
        return data


# For mapping the returned data for response payload.
class BaselineMethodologyTypesPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(MethodologyTypeSchemaBase))


class MethodologyTypesPaginationSchema(PaginationSchema):
    items = fields.List(fields.Nested(MethodologyTypeSchemaBase))
