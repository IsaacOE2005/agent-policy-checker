import json
from collections import defaultdict

def load(path):
    with open(path) as f:
        return json.load(f)

def check(policy, logs):
    findings = []
    agents = policy["agents"]
    used = defaultdict(set)

    for e in logs:
        name, svc, act = e["agent"], e["service"], e["action"]

        if name not in agents:
            findings.append({"severity": "HIGH", "type": "shadow_agent",
                             "detail": f"{name} is not in the policy (shadow AI?) and did {svc}:{act}"})
            continue

        rules = agents[name]
        used[name].add((svc, act))

        if act in rules.get("denied", {}).get(svc, []):
            findings.append({"severity": "HIGH", "type": "denied_action",
                             "detail": f"{name} performed DENIED action {svc}:{act} at {e['time']}"})
        elif act not in rules.get("allowed", {}).get(svc, []):
            findings.append({"severity": "MEDIUM", "type": "not_allowed",
                             "detail": f"{name} did {svc}:{act}, which is not in its allowed list"})

    for name, rules in agents.items():
        if not rules.get("owner"):
            findings.append({"severity": "MEDIUM", "type": "no_owner",
                             "detail": f"{name} has no accountable owner"})
        for svc, acts in rules.get("allowed", {}).items():
            for act in acts:
                if (svc, act) not in used[name]:
                    findings.append({"severity": "LOW", "type": "unused_permission",
                                     "detail": f"{name} has {svc}:{act} but never used it (consider removing)"})
    return findings

if __name__ == "__main__":
    policy = load("policy.json")
    logs = load("agent_logs.json")
    findings = check(policy, logs)

    order = {"HIGH": 0, "MEDIUM": 1, "LOW": 2}
    findings.sort(key=lambda f: order[f["severity"]])

    for f in findings:
        print(f"[{f['severity']}] {f['type']}: {f['detail']}")

    with open("report.json", "w") as out:
        json.dump(findings, out, indent=2)
    print(f"\n{len(findings)} findings saved to report.json")
