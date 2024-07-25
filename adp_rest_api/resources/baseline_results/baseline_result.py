from flask_restful import Resource
from flask import current_app as adp_api, Response, request, jsonify
from sqlalchemy import desc

from adp_rest_api import db
from adp_rest_api.models import AdpBaselineResults
from adp_rest_api.resources.baseline_results.schemas.baseline_results import BaselineResultSchema, BaselineResultsPaginationSchema


class BaselineResult(Resource):
    """
    Contains methods around the CRUD operations with the adp_baseline_results table.
    """
    def __init__(self):
        pass

    def get(self) -> Response:
        """
        Retrieve the baseline results for a specifically identified detection ID.
        :return: JSON object of fields
        """
        schema = BaselineResultSchema()
        request_params = schema.load(data=request.args)
        baked_query = db.session.query(AdpBaselineResults)
        if len(request_params) > 0:
            query_filters = list()
            for k, v in request_params.items():
                if k in ["verbose", "internal_only", "sort_descending"]:
                    continue
                elif k == 'start_time':
                    query_filters.append(AdpBaselineResults.date_time_utc >= v)
                elif k == 'end_time':
                    query_filters.append(AdpBaselineResults.date_time_utc <= v)
                elif '_regex' in k:
                    query_filters.append(getattr(AdpBaselineResults, k.replace("_regex", "")).regexp_match(pattern=v, flags="i"))
                elif k in ["detection_group", "detection_name"]:
                    query_filters.append(getattr(AdpBaselineResults, k).ilike(v))
                else:
                    query_filters.append(getattr(AdpBaselineResults, k) == v)

            if request_params.get("sort_descending"):
                baked_query = baked_query.filter(*query_filters).order_by(desc(AdpBaselineResults.date_time_utc))
            else:
                baked_query = baked_query.filter(*query_filters).order_by(AdpBaselineResults.date_time_utc)

        results = baked_query.paginate()
        return jsonify(BaselineResultsPaginationSchema().dump(results))
