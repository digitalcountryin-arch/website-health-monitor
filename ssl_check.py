"""Inspect the verified TLS certificate of an authorized host."""
import argparse
import json
import socket
import ssl
from datetime import datetime, timezone

def expiry_report(not_after, now=None):
    expiry = datetime.fromtimestamp(ssl.cert_time_to_seconds(not_after), timezone.utc)
    now = now or datetime.now(timezone.utc)
    return {"expires_at": expiry.isoformat(), "days_remaining": (expiry-now).days}

def inspect(host, port=443):
    context = ssl.create_default_context()
    with socket.create_connection((host, port), timeout=10) as connection:
        with context.wrap_socket(connection, server_hostname=host) as tls:
            return expiry_report(tls.getpeercert()["notAfter"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host")
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.host), indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
