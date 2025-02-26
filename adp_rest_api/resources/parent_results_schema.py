from marshmallow import Schema, fields
from flask import current_app as adp_rest_api
from marshmallow.validate import OneOf

from adp_rest_api.constants import TIME_AGG_CHOICES
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema
from adp_rest_api.app_helpers.custom_fields import ResponseJSON


class ResultsBaseSchema(CommonRequestParamsSchema, Schema):
    detection_id = fields.Integer(required=True)
    time_aggregation = fields.String(required=True, validate=OneOf(choices=TIME_AGG_CHOICES))
    start_time = fields.DateTime(required=True, load_only=True)
    end_time = fields.DateTime(required=True, load_only=True)
    detection_group = fields.Str()
    detection_group_regex = fields.Str(load_only=True)
    date_time_utc = fields.String(dump_only=True)
    detection_period_group = fields.String(dump_only=True)
    date_time = fields.String(dump_only=True)
    detection_name = fields.String()
    detection_name_regex = fields.String(load_only=True)
    expected_observation_count = fields.Integer(dump_only=True)
    observation_count = fields.Integer(dump_only=True)
    expected_value = fields.Number(dump_only=True)
    lower_baseline = fields.Number(dump_only=True)
    lower_threshold = fields.Number(dump_only=True)
    metric_value = fields.Integer(dump_only=True)
    upper_baseline = fields.Number(dump_only=True)
    upper_threshold = fields.Number(dump_only=True)
    final_anomaly = fields.Boolean(dump_only=True)
    period_group_count = fields.Number(dump_only=True)
    days_in_baseline = fields.Integer(dump_only=True)
    meta_data = ResponseJSON(dump_only=True)
    meta_data_json = fields.String(dump_only=True)
    uscc_ci_name = fields.String(dump_only=True)
    rec_create_date = fields.String(dump_only=True)
    last_update_date = fields.String(dump_only=True)
    published_flag = fields.Boolean(dump_only=True)
    realtime_transition_date = fields.String(dump_only=True)
    baseline_transition_date = fields.String(dump_only=True)
