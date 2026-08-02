import logging
import os
from datetime import datetime


# 当前项目根目录
PROJECT_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "../../"
    )
)


LOG_DIR = os.path.join(
    PROJECT_DIR,
    "logs"
)


if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)


log_file = os.path.join(
    LOG_DIR,
    datetime.now().strftime("%Y%m%d") + ".log"
)


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(
            log_file,
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ]
)


logger = logging.getLogger(__name__)