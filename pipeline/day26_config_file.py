"""JSON config loading."""
import json
from pipeline.day02_config import Config
def load_config(text):
    data=json.loads(text); return Config(**{k:v for k,v in data.items() if k in Config.__dataclass_fields__}).validate()
