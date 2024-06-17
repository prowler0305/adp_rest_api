from flask import request, current_app as platform_api

from adp_rest_api.resources.base_schemas import RequestPathParamsSchema, RequestQueryParamsSchema, \
    RequestBodyParamsSchema
from adp_rest_api.resources.errors import InternalServerError


class ApiUtils:

    @classmethod
    def schema_check(cls, schema=None, json_data=None, title=None):
        # load and validate
        return schema.load(data=json_data, unknown="INCLUDE")

    @classmethod
    def request_schemas_load(cls, schemas):
        """

        :param schemas:
        :return:
        """
        valid_schema_instance = False
        if not isinstance(schemas, list):
            schemas = [schemas]

        result_path, result_query, result_body = {}, {}, {}
        for schema in schemas:
            if isinstance(schema, RequestPathParamsSchema):
                valid_schema_instance = True
                # path params
                result_path.update(cls.schema_check(
                    schema=schema,
                    json_data=request.view_args,
                    title='One or more request url path parameters did not validate'))

            if isinstance(schema, RequestQueryParamsSchema):
                valid_schema_instance = True
                # query params
                result_query.update(cls.schema_check(
                    schema=schema,
                    json_data=request.args,
                    title='One or more request url query parameters did not validate'))

            if isinstance(schema, RequestBodyParamsSchema):
                valid_schema_instance = True
                # body params
                result_body.update(cls.schema_check(
                    schema=schema,
                    json_data=request.form,
                    title='One or more request body parameters did not validate'))

            if not valid_schema_instance:
                platform_api.logger.error(f"Schema {schema.__class__.__name__} is not an instance of one of the valid api spec "
                                          f"base schema classes")
                raise InternalServerError

        return {
            'path': result_path,
            'query': result_query,
            'body': result_body,
        }