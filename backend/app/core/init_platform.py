import os
from app.core.config import PLATFORM_DATA_PATH


REQUIRED_DIRS = [
    "projects",
    "builder",
    "logs",
    "tmp",
    "nginx/active",
    "nginx/disabled",
    "nginx/templates",
]


def init_platform():
    for directory in REQUIRED_DIRS:
        path = os.path.join(PLATFORM_DATA_PATH, directory)

        if not os.path.exists(path):
            os.makedirs(path, exist_ok=True)