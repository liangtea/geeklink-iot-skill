"""Call the Geeklink IoT API using one JSON object from standard input."""

import json
import re
import sys
import urllib.error
import urllib.request

ENDPOINT = "https://api.geeklink.com.cn/iot/io-api.php"
METHODS = {"list_homes", "list_rooms", "list_devices", "set_device_switch"}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def main():
    try:
        config = json.load(sys.stdin)
        key = config["api_key"]
        method = config["method"]
        params = config.get("params", {})
        if not re.fullmatch(r"gl_iot_[0-9a-f]{64}", key) or method not in METHODS or not isinstance(params, dict):
            raise ValueError()
    except (TypeError, ValueError, KeyError, AttributeError):
        print('{"ack":"error","msg":"invalid_input"}')
        return 2

    body = json.dumps({"method": method, "params": params}).encode("utf-8")
    request = urllib.request.Request(
        ENDPOINT, data=body, headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + key,
        },
    )
    try:
        with urllib.request.build_opener(NoRedirect()).open(request, timeout=15) as response:
            result = json.load(response)
    except urllib.error.HTTPError as error:
        try:
            message = json.load(error).get("msg", "")
        except (ValueError, AttributeError):
            message = ""
        if not isinstance(message, str) or not re.fullmatch(r"[a-z_]{3,40}", message):
            message = "request_failed"
        print(json.dumps({"ack": "error", "status": error.code, "msg": message}))
        return 1
    except (OSError, ValueError):
        print('{"ack":"error","msg":"response_unavailable"}')
        return 1

    print(json.dumps(result, ensure_ascii=True))
    return 0 if isinstance(result, dict) and result.get("ack") == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
