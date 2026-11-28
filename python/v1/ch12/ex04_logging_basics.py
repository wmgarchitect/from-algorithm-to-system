"""Logging: messages with a level, filtered by configuration."""
import logging
import sys

logging.basicConfig(stream=sys.stdout, level=logging.INFO,
                    format="%(levelname)-8s %(name)s: %(message)s")
log = logging.getLogger("rooms")

log.debug("parsed row %s", 3)
log.info("loaded %d rooms", 3)
log.warning("room %s has no area", "R104")
log.error("schedule %s could not be read", "L02.csv")
logging.getLogger("rooms.areas").info("child loggers pass messages up")
