from src.engine import WorkflowEngine
import json, os

config_path = os.path.join(os.path.dirname(__file__), '..', 'config', 'workflow_config.json')
with open(config_path) as f:
    config = json.load(f)

engine = WorkflowEngine(config)

def test_valid():
    req = {"request_id": "1", "amount": 10000, "age": 30}
    res = engine.process(req)
    assert res["status"] in ["approved", "retry_failed"]

def test_invalid():
    req = {"request_id": "2", "amount": 10000}
    res = engine.process(req)
    assert res["status"] == "rejected"

def test_duplicate():
    req = {"request_id": "3", "amount": 10000, "age": 30}
    engine.process(req)
    res = engine.process(req)
    assert res["status"] == "duplicate"
