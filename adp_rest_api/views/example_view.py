import os

import requests
import json
from flask.views import MethodView
from flask import current_app as adp_rest_api, url_for, redirect


from adp_rest_api.app_helpers.app_helpers import AppHelpers
from adp_rest_api.decorators import templated


class ExampleView(MethodView):
    """
    Example of a Flask Method View that serves as the encapsulation class that handles HTTP method based request from
    a client returning an HTML template.

    MethodViews serve as a way to provide a mechanism for serving up a front end interface via Flask framework.

    To understand more about Method View see the Flask documentation.

    Feel free refactor this to suite your needs or remove it if not needed.
    """
    def __init__(self):
        self.template_render_dict = dict()

    @templated()
    def get(self):
        """
        Render an initial home page HTML template, located in the templates directory using the Flask basic frontend
        capabilities with Jinja2 and bootstrap.
        :return:
        """

        return self.template_render_dict
