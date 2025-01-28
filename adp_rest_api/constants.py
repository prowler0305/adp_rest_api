from flask import current_app as adp_rest_api
DATETIME_FORMAT = adp_rest_api.config.get("DATETIME_FORMAT")
TIME_AGG_CHOICES = ["1M", "5M", "QH", "HR", "DY", "IW", "WK", "MO", "YR"]
