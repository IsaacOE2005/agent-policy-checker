
cat > README.md <<'EOF'
# Agent Access Policy Checker

## Overview

Agent Access Policy Checker is a Python-based security auditing tool that evaluates AI agent activity against predefined access policies.

The project demonstrates how organizations can identify potentially risky AI agent behavior by comparing an agent's actual actions with its assigned permissions.

It was built as an independent learning project inspired by the Discover, Govern, and Protect approach to AI agent security discussed in SailPoint's agentic AI materials. It is not affiliated with or part of SailPoint's products.

## Features

The checker identifies six types of security and governance concerns:

- **Shadow Agents:** Detects agents performing actions without being registered in the access policy.
- **Denied Actions:** Flags agents attempting explicitly prohibited actions.
- **Unauthorized Actions:** Identifies actions that are not included in an agent's allowed permissions.
- **Missing Ownership:** Detects agents without an assigned accountable owner.
- **Unused Permissions:** Identifies allowed permissions that do not appear in the activity logs.
- **Severity Classification:** Categorizes findings as HIGH, MEDIUM, or LOW.

## Project Structure

```text
agent-policy-checker/
├── policy.json       # Defines agent ownership and access permissions
├── agent_logs.json   # Contains sample AI agent activity logs
├── checker.py       # Evaluates activity against access policies
├── report.json      # Generated security findings
└── README.md        # Project documentation
```

## Requirements

- Python 3.8 or newer
- Ubuntu or another Linux environment

No external Python packages are required for the core checker.

## How to Run

1. Clone the repository:

   ```bash
   git clone <your-repository-url>
   ```

2. Navigate into the project directory:

   ```bash
   cd agent-policy-checker
   ```

3. Run the checker:

   ```bash
   python3 checker.py
   ```

4. Review the findings printed in the terminal.

5. Open `report.json` to inspect the generated security report:

   ```bash
   cat report.json
   ```

## How It Works

The project uses three main components:

1. **Access Policy (`policy.json`):** Defines each agent, its owner, and its allowed or denied actions.
2. **Activity Logs (`agent_logs.json`):** Provides sample records of actions performed by AI agents.
3. **Policy Checker (`checker.py`):** Compares logged activity against defined permissions, identifies governance issues, and generates a report.

Findings are sorted by severity to help reviewers prioritize potential risks.

## Security Concepts Demonstrated

- Identity and access governance
- Least-privilege access
- Non-human identity (NHI) management
- AI agent ownership and accountability
- Unauthorized access detection
- Shadow AI discovery
- Security monitoring and risk prioritization

## Limitations and Future Improvements

This is a simplified educational prototype that uses static JSON policies and sample activity logs.

It does not currently enforce access restrictions or connect to real AI agents, cloud services, or enterprise identity platforms.

Potential future improvements include:

- Integrating with real agent activity logs and external services.
- Adding real-time policy enforcement to block unauthorized actions before execution.
- Supporting time-limited and just-in-time permissions.
- Implementing approval workflows for sensitive actions.
- Adding a user interface for reviewing security findings.
- Introducing automated alerts and more detailed audit reporting.

## Author

Isaac Emefiele

Independent Python project exploring AI agent access governance and identity security.
EOF
