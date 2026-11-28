"""Two tracebacks in one: an error raised while handling another."""
import json


def load(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        log.write("bad JSON\n")


load("{'id': 'W1'}")
