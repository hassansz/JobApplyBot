from loguru import logger

logger.remove()

logger.add(
    lambda msg: print(msg, end=""),
    level="INFO"
)

logger.add(
    "logs/jobbot.log",
    rotation="5 MB",
    retention="30 days",
    level="DEBUG"
)