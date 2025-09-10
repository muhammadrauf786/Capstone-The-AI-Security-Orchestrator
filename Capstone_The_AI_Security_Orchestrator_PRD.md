# Product Requirements Document (PRD)

**Project Title:** Capstone: AI DevSecOps Pipeline (The AI Security Orchestrator)
**Category:** Python - AI Security & Privacy Tools
**Target Audience:** DevSecOps Engineers, Security Architects.

## 1. Executive Summary & Objective
The AI Security Orchestrator is the Capstone project for Month 10. It simulates a DevSecOps pipeline agent that orchestrates multiple security checks (representing the tools built throughout the month: e.g., IAM, Cookies, File Uploads). It takes a simulated project configuration, runs mock security checks, and uses an LLM to generate an executive summary report detailing the overall risk posture and prioritizing remediations.

## 2. Core Features & Capabilities
- **Pipeline Orchestration:** Reads a pipeline configuration file representing different security targets (IAM policies, application cookies, file uploads).
- **Simulated Scanners:** Runs mock versions of the tools developed over the past 30 days to generate a unified list of security findings.
- **AI Executive Summary:** Feeds the combined findings into OpenAI to generate a prioritized, executive-level DevSecOps report.
- **Reporting:** Structured JSON output with the final AI assessment.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `json`

### 3.1 Required Directory Structure
```text
Capstone_The_AI_Security_Orchestrator/
├── Capstone_The_AI_Security_Orchestrator_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── pipeline_orchestrator.py
└── tests/
    └── test_pipeline_orchestrator.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Enterprise DevSecOps Pipeline documentation.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for AI DevSecOps Capstone`.
  - **Commit 2:** Message: `Implement simulated scanner orchestration engine`.
  - **Commit 3:** Message: `Integrate LLM for executive summary generation`.

## 5. Security & Edge Cases
- **Token Limits:** The orchestrator must summarize findings before sending them to the LLM to avoid exceeding token limits in a real-world scenario.
