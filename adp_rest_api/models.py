from datetime import datetime

from flask import current_app as adp_rest_api
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import declarative_base

db = SQLAlchemy()


class AdpDetectedResults(db.Model):
    __table_args__ = {"schema": "adp_beta"}
    detection_id = db.Column(db.BigInteger(), primary_key=True)
    detection_group = db.Column(db.String(550), primary_key=True)
    date_time_utc = db.Column(db.DateTime(), primary_key=True)
    detection_period_group = db.Column(db.String(100))
    date_time = db.Column(db.TIMESTAMP(), primary_key=True)
    observation_count = db.Column(db.Numeric())
    expected_observation_count = db.Column(db.Numeric())
    metric_value = db.Column(db.Numeric())
    expected_value = db.Column(db.Numeric())
    lower_threshold = db.Column(db.Numeric())
    upper_threshold = db.Column(db.Numeric())
    period_group_count = db.Column(db.Numeric())
    days_in_baseline = db.Column(db.Numeric())
    final_anomaly = db.Column(db.Numeric())
    meta_data = db.Column(db.String(9192))
    published_flag = db.Column(db.Numeric())
    realtime_transition_date = db.Column(db.TIMESTAMP())
    rec_create_date = db.Column(db.DateTime())
    time_aggregation = db.Column(db.String(2))
    detection_name = db.Column(db.String(255))

    def __init__(self, detection_id, detection_group, date_time_utc, detection_period_group, date_time, observation_count,
                 expected_observation_count, metric_value, expected_value, lower_threshold, upper_threshold, period_group_count,
                 days_in_baseline, final_anomaly, meta_data, published_flag, realtime_transition_date, rec_create_date=datetime.utcnow()):
        self.detection_id = detection_id
        self.detection_group = detection_group
        self.date_time_utc = date_time_utc
        self.detection_period_group = detection_period_group
        self.date_time = date_time
        self.observation_count = observation_count
        self.expected_observation_count = expected_observation_count
        self.metric_value = metric_value
        self.expected_value = expected_value
        self.lower_threshold = lower_threshold
        self.upper_threshold = upper_threshold
        self.period_group_count = period_group_count
        self.days_in_baseline = days_in_baseline
        self.final_anomaly = final_anomaly
        self.meta_data = meta_data
        self.published_flag = published_flag
        self.realtime_transition_date = realtime_transition_date
        self.rec_create_date = rec_create_date
        
