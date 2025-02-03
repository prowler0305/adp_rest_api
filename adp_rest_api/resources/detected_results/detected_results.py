import json
from flask import Response, jsonify, current_app as adp_rest_api, request
from flask_restful import Resource
from sqlalchemy import desc

from adp_rest_api.database_utils.database_reflection import AdpDetectedResults
from adp_rest_api.models import db
from adp_rest_api.resources.base_schemas import CommonRequestParamsSchema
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
            for input_arg_name, input_arg_value in request_params.items():
                if input_arg_name in dir(CommonRequestParamsSchema):
                    continue
                elif input_arg_name == 'start_time':
                    query_filters.append(AdpDetectedResults.date_time_utc >= input_arg_value)
                elif input_arg_name == 'end_time':
                    query_filters.append(AdpDetectedResults.date_time_utc <= input_arg_value)
                elif '_regex' in input_arg_name:
                    query_filters.append(getattr(AdpDetectedResults, input_arg_name.replace("_regex", "")).regexp_match(pattern=input_arg_value, flags="i"))
                elif input_arg_name in ["detection_group", "detection_name"]:
                    query_filters.append(getattr(AdpDetectedResults, input_arg_name).ilike(input_arg_value))
                elif input_arg_name == 'anomalies_only':
                    query_filters.append(getattr(AdpDetectedResults, "final_anomaly") == 1)
                else:
                    query_filters.append(getattr(AdpDetectedResults, input_arg_name) == input_arg_value)
            if request_params.get("sort_descending"):
                baked_query = baked_query.filter(*query_filters).order_by(desc(AdpDetectedResults.date_time_utc))
            else:
                baked_query = baked_query.filter(*query_filters).order_by(AdpDetectedResults.date_time_utc)

        detection_results = baked_query.paginate(max_per_page=adp_rest_api.config.get("MAX_PER_PAGE_CAP"))
        return jsonify(DetectedResultsPaginationSchema().dump(detection_results))
