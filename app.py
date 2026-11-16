import os
import sys

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, PROJECT_ROOT)

from app import create_app
from app.config import TestingPostgresConfig

app = create_app(config_class=TestingPostgresConfig)

if __name__ == "__main__":
    app.run(debug=True)
