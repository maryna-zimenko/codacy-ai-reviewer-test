from shared_config import get_timeout, DEFAULT_RETRIES

# Correctness depends on values in shared_config.py, which is NOT in this diff.
# If get_timeout() returns 0 or None, the wait below may spin forever or crash.
def poll_until_ready(client):
      remaining = DEFAULT_RETRIES
