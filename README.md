# Capstone: The AI Security Orchestrator (DevSecOps Pipeline)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This is the Capstone project for Month 10 (Python AI Security). The AI Security Orchestrator simulates a DevSecOps pipeline agent. It runs mock security checks across multiple domains (IAM policies, Web Cookies, File Uploads) and compiles the findings. It then leverages OpenAI to generate an executive-level summary report, prioritizing risks and suggesting strategic remediations.

## Features
- **Pipeline Orchestration:** Reads a JSON pipeline configuration and executes relevant mock scanners.
- **Multi-Domain Scanning:** Consolidates findings from IAM, Web, and Binary security domains.
- **AI Executive Summary:** Summarizes technical findings into a high-level DevSecOps report suitable for management.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the orchestrator against a mock pipeline configuration:
```bash
python src/pipeline_orchestrator.py --config mock_pipeline.json
```
