import multiprocessing
import os

workers = int(os.environ.get("gunicorn_processes"))
bind = os.environ.get('gunicorn_bind', "0.0.0.0:8080")
forwarded_allow_ips = "*"
accesslog = "-"
errorlog = "-"
loglevel = os.environ.get("log_level", "INFO")
