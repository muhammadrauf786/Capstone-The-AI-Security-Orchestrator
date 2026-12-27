# Capstone The AI Security Orchestrator: AI DevSecOps Pipeline

A small Python simulation of a DevSecOps pipeline agent. It reads a JSON config, runs three mock scanners for IAM, web, and binary hardening, collects findings, and asks a model for an executive summary report.

Full write-up: https://muhammadrauf.com/ai-devsecops-pipeline-security-orchestrator-python/

## Honest scope, read first

The scanners detect nothing. They read self declared flags from the config: has_wildcards, has_privesc_actions, missing_httponly, csrf_vulnerable_forms, pie, and nx. Whoever writes the config writes the verdict, and an empty config passes with zero findings. Findings never change the exit code: five findings and a FAILED status still exit zero, so this cannot gate a release in CI. Findings are bare sentences with no severity, rule, resource, evidence, or remediation, so prioritization is left to the model guessing from prose. Config types are not validated: a string false counts as a finding, a string CSRF count crashes with TypeError, and a JSON list config crashes with AttributeError. No sample config ships with the repository. The model name is hardcoded and dated, the dependency is unpinned, temperature is unset, findings are sent verbatim with no cap or masking, and the report prints but is never saved. Live model behaviour was not verified in the 2026-12-27 check; fake model replies forced success, API error, empty choices, and empty content cases, all of which degrade into the summary field instead of crashing.

## Features

- Three mock scanners: IAM, web, binary hardening
- Single JSON report: status, total, findings, executive summary
- Summary failure degrades gracefully when package or key is missing
- One unit test covering the three mock scanners

## Installation

```bash
git clone https://github.com/muhammadrauf786/Capstone-The-AI-Security-Orchestrator.git
cd Capstone-The-AI-Security-Orchestrator
pip install -r requirements.txt
python src/pipeline_orchestrator.py --config mock_pipeline.json
```

Write your own config with iam, web, and binary sections. Set OPENAI_API_KEY for a live summary. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test passes. Probes on 2026-12-27 verified: five findings exit zero, empty config passes clean, string false counted, string CSRF count and list config crash, missing file exits one, missing flag exits two.

## Limitations

- Mock flags only, no real IAM, web, or binary detection
- Findings exit zero, cannot block a release
- No severity, evidence, deduplication, or saved report
- Config types unvalidated, no sample config included
- Hardcoded dated model, unpinned dependency

## Contributing

See CONTRIBUTING.md. Severity schema and exit code gating come before features.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
