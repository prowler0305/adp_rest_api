import multiprocessing
import os

port = os.environ.get("PORT", "8080")
workers = int(os.environ.get("gunicorn_processes", "2"))
timeout = int(os.environ.get("gunicorn_timeout_seconds", "300"))
bind = os.environ.get("gunicorn_bind", f"0.0.0.0:{port}")
forwarded_allow_ips = "*"
accesslog = "-"
errorlog = "-"
loglevel = os.environ.get("log_level", "INFO")
