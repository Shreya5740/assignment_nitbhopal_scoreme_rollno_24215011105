import json
import os
from src.engine import WorkflowEngine

config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'workflow_config.json')

with open(config_path) as f:
    config = json.load(f)

engine = WorkflowEngine(config)

request = {
    "request_id": "123",
    "amount": 20000,
    "age": 25
}

response = engine.process(request)
print(response)
