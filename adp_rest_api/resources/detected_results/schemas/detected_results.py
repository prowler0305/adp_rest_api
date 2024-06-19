from marshmallow import fields, Schema, INCLUDE, EXCLUDE

from adp_rest_api.resources.base_schemas import BaseSchema
#from adp_rest_api.resources.base_schemas import BaseSchema,JSON


class DetectedResultsSchema(Schema):
    # __envelope__ = {"single": "detected_result", "many": "detected_results"}
    class Meta:
        ordered = True
        unknown = EXCLUDE
    detection_id = fields.Integer(required=True)
    time_aggregation = fields.Str(dump_only=True)
    start_time = fields.DateTime(required=True, load_only=True)
    end_time = fields.DateTime(required=True, load_only=True)
    date_time_utc = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    detection_group = fields.Str()
    detection_group_regex = fields.Str(load_only=True)
    final_anomaly = fields.Boolean(dump_only=True)
    metric_value = fields.Integer(dump_only=True)
    lower_threshold = fields.Integer(dump_only=True)
    upper_threshold = fields.Integer(dump_only=True)
    detection_period_group = fields.Str(dump_only=True)
    date_time = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    observation_count = fields.Integer(dump_only=True)
    detection_name = fields.Str()
    expected_observation_count = fields.Integer(dump_only=True)
    expected_value = fields.Integer(dump_only=True)
    period_group_count = fields.Integer(dump_only=True)
    days_in_baseline = fields.Integer(dump_only=True)
    meta_data = fields.Str(dump_only=True)
    published_flag = fields.Boolean(dump_only=True)
    #realtime_transition_date = fields.DateTime(dump_only=True)
    rec_create_date = fields.DateTime(format='%Y-%m-%d %H:%M:%S', dump_only=True)
    detection_name_regex = fields.Str(load_only=True)
    anomalies_only = fields.Boolean(load_only=True)



class PaginationSchema(Schema):
    class Meta:
        ordered = True
        unknown = INCLUDE
    has_next = fields.Boolean(dump_only=True)
    has_prev = fields.Boolean(dump_only=True)
    next_num = fields.Integer(dump_only=True)
    page = fields.Integer(dump_only=True)
    pages = fields.Integer(dump_only=True)
    per_page = fields.Integer(dump_only=True)
    prev_num = fields.Integer(dump_only=True)
    total = fields.Integer(dump_only=True)
    items = fields.List(fields.Nested(DetectedResultsSchema))
