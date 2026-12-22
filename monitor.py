import argparse
import json
import time
from urllib.request import build_opener, HTTPRedirectHandler
from urllib.error import HTTPError
from urllib.parse import urlsplit

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def check(url):
    p = urlsplit(url)
    if p.scheme not in ("http","https") or not p.hostname or p.username or p.password:
        raise ValueError("Expected HTTP(S) URL without credentials")
    start = time.monotonic()
    try:
        with build_opener(NoRedirect()).open(url, timeout=10) as response:
            status = response.status
    except HTTPError as exc:
        status = exc.code
        exc.close()
    except OSError as exc:
        return {"url":url,"status":None,"error":str(exc)}
    return {"url":url,"status":status,"response_ms":round((time.monotonic()-start)*1000),"ok":200<=status<300}

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("urls",nargs="+")
    args=parser.parse_args()
    print(json.dumps([check(url) for url in args.urls],indent=2))
