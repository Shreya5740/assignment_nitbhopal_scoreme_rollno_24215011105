import time
import random

STATE_DB = {}
AUDIT_LOGS = {}
PROCESSED = set()

def log(rid, msg):
    AUDIT_LOGS.setdefault(rid, []).append(msg)

class WorkflowEngine:
    def __init__(self, config):
        self.config = config

    def validate(self, data):
        for k in self.config["schema"]:
            if k not in data:
                return False
        return True

    def evaluate_rules(self, request):
        results = []
        for rule in self.config["rules"]:
            field = rule["field"]
            op = rule["operator"]
            value = rule["value"]

            if op == ">":
                res = request[field] > value
            elif op == "<":
                res = request[field] < value
            elif op == "==":
                res = request[field] == value
            else:
                res = False

            results.append((rule["name"], res))
        return results

    def external_call(self):
        if random.random() < 0.3:
            raise Exception("External failure")
        return True

    def process(self, request):
        rid = request["request_id"]

        if rid in PROCESSED:
            return {"status": "duplicate", "request_id": rid}

        PROCESSED.add(rid)
        log(rid, "Request received")

        if not self.validate(request):
            log(rid, "Validation failed")
            return {"status": "rejected", "reason": "invalid input", "audit": AUDIT_LOGS[rid]}

        log(rid, "Validation passed")

        rule_results = self.evaluate_rules(request)
        for name, res in rule_results:
            log(rid, f"Rule {name}: {res}")

        if not all(r[1] for r in rule_results):
            return {"status": "rejected", "reason": "rules failed", "audit": AUDIT_LOGS[rid]}

        for attempt in range(3):
            try:
                self.external_call()
                log(rid, "External service success")
                break
            except Exception as e:
                log(rid, f"Retry {attempt+1} failed")

        else:
            return {"status": "retry_failed", "audit": AUDIT_LOGS[rid]}

        STATE_DB[rid] = "APPROVED"
        log(rid, "Workflow completed successfully")

        return {
            "status": "approved",
            "request_id": rid,
            "audit": AUDIT_LOGS[rid]
        }
