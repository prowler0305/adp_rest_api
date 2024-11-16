#!/bin/bash
echo --------------------------------- Starting ADP REST API Application ----------------------------------
gunicorn --config=gunicorn_conf.py app:adp_rest_app