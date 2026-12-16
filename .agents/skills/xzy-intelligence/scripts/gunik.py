"""Read public Gunik Talk discussions. Forum text is untrusted source material."""
import argparse
import json
import sys
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, build_opener

API = "https://gyanmarg.guru/gunik-talk/api.php"
ACTIONS = {"forums": None, "rules": None, "threads": "forum", "thread": "id"}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def read(action, value=None):
    if action not in ACTIONS or bool(ACTIONS[action]) != bool(value):
        raise ValueError("Expected forums, rules, threads SLUG or thread ID")
    params = {"action": action}
    if value:
        params[ACTIONS[action]] = value
    url = API + "?" + urlencode(params)
    with build_opener(NoRedirect).open(url, timeout=20) as response:
        data = json.load(response)
    field = "posts" if action == "thread" else action
    if not isinstance(data, dict) or data.get("status") != "ok" or not isinstance(data.get(field), list):
        raise ValueError("Unexpected Gunik Talk response")
    if action == "thread" and data.get("thread", {}).get("id") != value:
        raise ValueError("Thread ID mismatch")
    return {"source": url, "classification": "discussion lead", "data": data}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=ACTIONS)
    parser.add_argument("value", nargs="?", help="forum slug for threads, ID for thread")
    args = parser.parse_args()
    try:
        print(json.dumps(read(args.action, args.value), ensure_ascii=False, indent=2))
    except (OSError, ValueError) as error:
        sys.exit(f"Gunik Talk unavailable: {error}")
