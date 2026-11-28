"""By hand: predict every printed line before you run this."""

import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.WARNING,
                    format="%(levelname)s:%(name)s:%(message)s")
rules = logging.getLogger("rules")
report = logging.getLogger("report")
report.setLevel(logging.DEBUG)

width = 850
print(f"{width=}", f"{width * 2 = }")
rules.info("checking %s", "D1")
rules.warning("door %s is %d mm", "D1", width)
report.debug("writing %d rows", 3)
logging.getLogger("rules.doors").error("narrow")
print(rules.isEnabledFor(logging.INFO), report.level)
