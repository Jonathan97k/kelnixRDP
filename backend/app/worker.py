"""Background worker entry point.

The first release keeps processing deliberately conservative. Future pipeline stages
will consume persisted jobs here (transcription -> highlight selection -> rendering).
"""
import logging
import os
import time
from pathlib import Path

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
log = logging.getLogger("kelnix.worker")


def main() -> None:
    data_dir = Path(os.getenv("DATA_DIR", "/data"))
    (data_dir / "uploads").mkdir(parents=True, exist_ok=True)
    (data_dir / "outputs").mkdir(parents=True, exist_ok=True)
    log.info("Kelnix worker is online; watching pipeline will be enabled in the jobs milestone.")
    while True:
        time.sleep(30)


if __name__ == "__main__":
    main()
