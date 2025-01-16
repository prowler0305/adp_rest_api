import json
from flask import Response, jsonify, current_app as adp_rest_api, request
from flask_restful import Resource
from sqlalchemy import desc

from adp_rest_api.database_utils.database_reflection import AdpDetectedResults
from adp_rest_api.models import db
from adp_rest_api.resources.detected_results.schemas.detected_results import DetectedResultsSchema, DetectedResultsPaginationSchema


class DetectedResults(Resource):
    """
    Contains methods around interacting with the anomaly detected results table.
    """
    def __init__(self):
        pass

    def get(self) -> Response:
        """
        Retrieve a Detected anomaly result by the primary key (id).
        return: JSON object of fields
        """
        schema = DetectedResultsSchema()
        request_params = schema.load(data=request.args)
        baked_query = db.session.query(AdpDetectedResults)
        if len(request_params) > 0:
            query_filters = list()
            for k, v in request_params.items():
                if k in ["verbose", "internal_only", "sort_descending"]:
                    continue
                elif k == 'start_time':
                    query_filters.append(AdpDetectedResults.date_time_utc >= v)
                elif k == 'end_time':
                    query_filters.append(AdpDetectedResults.date_time_utc <= v)
                elif '_regex' in k:
                    query_filters.append(getattr(AdpDetectedResults, k.replace("_regex", "")).regexp_match(pattern=v, flags="i"))
                elif k in ["detection_group", "detection_name"]:
                    query_filters.append(getattr(AdpDetectedResults, k).ilike(v))
                elif k == 'anomalies_only':
                    query_filters.append(getattr(AdpDetectedResults, "final_anomaly") == 1)
                else:
                    query_filters.append(getattr(AdpDetectedResults, k) == v)
            if request_params.get("sort_descending"):
                baked_query = baked_query.filter(*query_filters).order_by(desc(AdpDetectedResults.date_time_utc))
            else:
                baked_query = baked_query.filter(*query_filters).order_by(AdpDetectedResults.date_time_utc)

        detection_results = baked_query.paginate(max_per_page=adp_rest_api.config.get("MAX_PER_PAGE_CAP"))
        return jsonify(DetectedResultsPaginationSchema().dump(detection_results))
