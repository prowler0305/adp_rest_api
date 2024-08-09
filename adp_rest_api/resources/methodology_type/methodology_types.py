from flask_restful import Resource
from flask import current_app as adp_api, Response, request, jsonify
from sqlalchemy import desc

from adp_rest_api import db
from adp_rest_api.models import AdpMethodologyType
from adp_rest_api.resources.methodology_type.schemas.methodology_type import MethodologyTypeSchema, MethodologyTypesPaginationSchema


class MethodologyTypes(Resource):
    """
    Contains methods around the CRUD operations with the adp_methodology_type table.
    """
    def __init__(self):
        pass

    def get(self) -> Response:
        """
        Retrieve the methodology_type(s) identified by the filter criteria.
        :return: JSON object of fields
        """
        schema = MethodologyTypeSchema()
        request_params = schema.load(data=request.args)
        baked_query = db.session.query(AdpMethodologyType)
        if len(request_params) > 0:
            query_filters = list()
            for k, v in request_params.items():
                if k in ["verbose", "internal_only", "sort_descending"]:
                    continue
                elif '_regex' in k:
                    query_filters.append(getattr(AdpMethodologyType, k.replace("_regex", "")).regexp_match(pattern=v, flags="i"))
                elif k in ["detection_group", "detection_name"]:
                    query_filters.append(getattr(AdpMethodologyType, k).ilike(v))
                else:
                    query_filters.append(getattr(AdpMethodologyType, k) == v)

            baked_query = baked_query.filter(*query_filters)
        results = baked_query.paginate()
        return jsonify(MethodologyTypesPaginationSchema().dump(results))
