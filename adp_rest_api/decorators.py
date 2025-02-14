from functools import wraps
from typing import Literal

from flask import request, render_template, Response, jsonify, make_response
from marshmallow import Schema


def templated(template=None):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            template_name = template
            if template_name is None:
                template_name = request.endpoint \
                                    .replace('.', '/') + '.html'
            ctx = f(*args, **kwargs)
            if ctx is None:
                ctx = {}
            elif not isinstance(ctx, dict):
                return ctx
            return render_template(template_name, **ctx)
        return decorated_function
    return decorator


def conditional_marshal(return_schema: Schema):
    def decorator(func):
        @wraps(func)
        def decorated_function(*args, **kwargs) -> Response:
            return_nt = func(*args, **kwargs)
            if not return_nt.return_code and return_nt.api_resp is not None:
                return make_response(return_nt.api_resp.content, return_nt.api_resp.status_code,
                                     return_nt.api_resp.headers.items())
            return jsonify(return_schema.dump(return_nt.resp_dict))
        return decorated_function
    return decorator


def conditional_marshal_override_schema(return_schema: Schema = None):
    def decorator(func):
        @wraps(func)
        def decorated_function(*args, **kwargs) -> Response:
            return_nt, return_schema_override = func(*args, **kwargs)
            if not return_nt.return_code and return_nt.api_resp is not None:
                return make_response(return_nt.api_resp.content, return_nt.api_resp.status_code,
                                     return_nt.api_resp.headers.items())
            if return_schema_override is not None:
                return jsonify(return_schema_override.dump(return_nt.resp_dict))
            return jsonify(return_schema.dump(return_nt.resp_dict))
        return decorated_function
    return decorator
