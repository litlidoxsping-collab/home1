import logging
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s:%(levelname)s - %(message)s"
)

current_date = datetime.now().strftime("%Y-%m-%d")

logging.info(current_date)



2
import logging

logging.basicConfig(
    level=logging.ERROR,
    filename="logs.log",
    filemode="w",
    format="We have next logging message:%(asctime)s:%(levelname)s - %(message)s"
)

try:
    print(10 / 0)
except Exception:
    logging.exception("Exception")