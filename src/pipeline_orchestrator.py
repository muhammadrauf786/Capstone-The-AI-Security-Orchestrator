import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def load_pipeline_config(filepath: str) -> dict:
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading pipeline configuration: {e}")
        sys.exit(1)

def mock_iam_scanner(iam_config: dict) -> list:
    findings = []
    if iam_config.get("has_wildcards", False):
        findings.append("IAM: Detected wildcard '*' on critical resources.")
    if iam_config.get("has_privesc_actions", False):
        findings.append("IAM: Detected dangerous actions like 'iam:CreateUser'.")
    return findings

def mock_web_scanner(web_config: dict) -> list:
    findings = []
    if web_config.get("missing_httponly", False):
        findings.append("WEB: Session cookie missing HttpOnly flag.")
    if web_config.get("csrf_vulnerable_forms", 0) > 0:
        findings.append(f"WEB: Found {web_config['csrf_vulnerable_forms']} forms vulnerable to CSRF.")
    return findings

def mock_binary_scanner(bin_config: dict) -> list:
    findings = []
    if not bin_config.get("pie", True):
        findings.append("BIN: Executable compiled without PIE.")
    if not bin_config.get("nx", True):
        findings.append("BIN: Executable compiled without NX bit.")
    return findings

def ai_executive_summary(all_findings: list) -> str:
    if not openai:
        return "OpenAI not installed. Summary generation skipped."
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "OPENAI_API_KEY not set. Summary generation skipped."

    openai.api_key = api_key
    
    findings_str = "\n".join(f"- {f}" for f in all_findings)
    
    prompt = f"""You are a Virtual CISO (Chief Information Security Officer).
I ran a DevSecOps pipeline and aggregated the following security findings across IAM, Web, and Binary components:
{findings_str}

Please write a brief Executive Summary (3-4 sentences). 
Categorize the overall risk posture (Low, Medium, High, or Critical), highlight the most pressing vulnerability, and state the immediate next steps for the engineering team.
"""
    
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an executive security reporter."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=250
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"

def main():
    parser = argparse.ArgumentParser(description="AI DevSecOps Pipeline Orchestrator")
    parser.add_argument("--config", type=str, required=True, help="Path to pipeline JSON config")
    args = parser.parse_args()

    print(f"[*] Initializing DevSecOps Pipeline with config: {args.config}")
    config = load_pipeline_config(args.config)
    
    all_findings = []
    
    print("[*] Running IAM Security Checks...")
    iam_findings = mock_iam_scanner(config.get("iam", {}))
    all_findings.extend(iam_findings)
    
    print("[*] Running Web Application Security Checks...")
    web_findings = mock_web_scanner(config.get("web", {}))
    all_findings.extend(web_findings)
    
    print("[*] Running Binary Exploit Mitigation Checks...")
    bin_findings = mock_binary_scanner(config.get("binary", {}))
    all_findings.extend(bin_findings)
    
    if not all_findings:
        print("[+] Pipeline completed successfully. 0 findings. Great job!")
        sys.exit(0)
        
    print(f"[!] Pipeline completed with {len(all_findings)} findings.")
    print("[*] Compiling findings and requesting AI Executive Summary...")
    
    executive_summary = ai_executive_summary(all_findings)
    
    report = {
        "pipeline_status": "FAILED" if len(all_findings) > 0 else "PASSED",
        "total_findings": len(all_findings),
        "detailed_findings": all_findings,
        "ai_executive_summary": executive_summary
    }
    
    print("\n==========================================")
    print("      DEVSECOPS PIPELINE FINAL REPORT")
    print("==========================================")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
