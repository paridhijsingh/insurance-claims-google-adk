# Insurance Claims Hierarchical Orchestrator (Google ADK Pattern)

This project implements a **Hierarchical Planner-Executor** architecture as the fourth milestone in an end-to-end insurance claims resolution framework.

Unlike flat agentic loops, this system utilizes a "Manager-Worker" pattern:

- **Planner Agent**: Acts as the cognitive supervisor, decomposing incoming claims into discrete, logical sub-tasks.
- **Executor Agents (Workers)**: Specialized modules that execute specific tool-calling operations (Policy Verification, OCR Extraction, Fraud Risk Assessment).

## 🏗️ Architecture Design

- **Supervision**: Decouples high-level task planning from low-level API execution.
- **Task Delegation**: Workers are modular and independently testable.
- **State Management**: Uses Pydantic to ensure memory consistency across the planner-worker lifecycle.

## 🛠️ Getting Started

1. **Prerequisites**: Ensure `pydantic` and `anthropic` (or simulator) are installed.
2. **Execution**:
   ```bash
   python3 agent_adk.py
   ```
