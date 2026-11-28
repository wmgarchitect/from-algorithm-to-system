"""logger.exception records the message and the full traceback."""
import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO,
                    format="%(levelname)s %(name)s: %(message)s")
log = logging.getLogger("audit")


def area(row):
    return float(row["area"])


for row in [{"id": "R1", "area": "21.0"}, {"id": "R2", "area": "n/a"}]:
    try:
        print(row["id"], area(row))
    except ValueError:
        log.exception("skipping %s", row["id"])
