from marshmallow import Schema, fields

from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema
from adp_rest_api.app_helpers.custom_fields import ResponseJSON


class ResultsBaseSchema(CommonRequestParamsSchema, Schema):
    detection_id = fields.Integer(required=True)
    time_aggregation = fields.String(dump_only=True)
    start_time = fields.DateTime(required=True, load_only=True)
    end_time = fields.DateTime(required=True, load_only=True)
    detection_group = fields.Str()
    detection_group_regex = fields.Str(load_only=True)
    date_time_utc = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    detection_period_group = fields.String(dump_only=True)
    date_time = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    detection_name = fields.String()
    detection_name_regex = fields.String(load_only=True)
    expected_observation_count = fields.Integer(dump_only=True)
    expected_value = fields.Number(dump_only=True)
    lower_baseline = fields.Number(dump_only=True)
    upper_baseline = fields.Number(dump_only=True)
    lower_threshold = fields.Number(dump_only=True)
    upper_threshold = fields.Number(dump_only=True)
    period_group_count = fields.Number(dump_only=True)
    days_in_baseline = fields.Integer(dump_only=True)
    meta_data = ResponseJSON(dump_only=True)
    uscc_ci_name = fields.String(dump_only=True)
    rec_create_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    last_update_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)