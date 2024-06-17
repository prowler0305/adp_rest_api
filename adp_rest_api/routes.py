from flask import current_app as adp_rest_api

"""
Import statements for <Flask.MethodView> subclasses go here.
Example:
"""
from adp_rest_api.views.example_view import ExampleView

example_view = ExampleView.as_view(name="example_view")


adp_rest_api.add_url_rule('/', view_func=example_view, methods=['GET'])
