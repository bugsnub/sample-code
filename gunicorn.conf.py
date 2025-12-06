# Gunicorn configuration file
import multiprocessing

# Server socket
bind = "0.0.0.0:5000"
backlog = 2048

# Worker processes
workers = 4
worker_class = "sync"
worker_connections = 1000
threads = 2
timeout = 30
keepalive = 2

# Logging - use "-" for stdout/stderr (Docker best practice)
accesslog = "-"  # stdout
errorlog = "-"   # stderr
loglevel = "debug"
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s" %(D)s'

# Process naming
proc_name = "flask-app"

# Server mechanics
daemon = False
pidfile = None
umask = 0
user = None
group = None
tmp_upload_dir = None

# SSL (if needed in future)
# keyfile = None
# certfile = None

# Performance
preload_app = True
max_requests = 1000
max_requests_jitter = 50

# Graceful timeout
graceful_timeout = 30

