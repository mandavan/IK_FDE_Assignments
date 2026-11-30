# ── Logging ───────────────────────────────────────────────
import logging
import sys


def setup_logger(name:str = "snackstack") -> logging.Logger:
    logger = logging.getLogger(name)
    

    # Create console handler and set level to debug
    if not logger.handlers:
        ch = logging.StreamHandler(sys.stdout)
        ch.setFormatter(logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s"))
        ch.setLevel(logging.DEBUG)
        logger.addHandler(ch)

    logger.setLevel(logging.INFO)
    return logger