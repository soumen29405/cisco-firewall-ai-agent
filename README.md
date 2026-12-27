# Cisco Firewall AI Agent

Read-only Python inventory assistant for Cisco Secure Firewall Management Center (on-premises FMC). Educational prototype, not production software.

## Architecture

Operator → CLI agent → fixed inventory tools → FMC REST API (HTTPS)
                                  ↓
                      sanitized inventory → optional LLM → report

The model cannot call arbitrary APIs or execute firewall changes. Only the devices and access policy list endpoints are implemented. This is not a general autonomous management agent.

## Quick start (offline mock)

Python 3.10+; no dependencies for mock mode.

```bash
python agent.py "List managed firewalls"
python -m unittest discover -s tests -v
```

Mock mode prints both synthetic inventories, regardless of question, unless the optional LLM is enabled. No network connection is required.

## Live FMC (authorized lab only)

Use a dedicated least-privilege API account with read access to devices and policies, a verified FMC certificate, and an authorized domain UUID. Confirm endpoint compatibility with your FMC version. The authentication token is requested using Cisco's documented POST; inventory operations are GET only. Pagination is capped at 10 pages of 100 records; larger inventories fail rather than silently truncate. No token refresh is implemented; rerun if expired.

PowerShell example (use your approved secret-management process rather than storing credentials in source control):

```powershell
$env:FMC_URL="https://fmc.example.internal"
$env:FMC_USERNAME="api-readonly"
$env:FMC_PASSWORD="retrieve-from-approved-secret-store"
$env:FMC_DOMAIN_UUID="your-domain-uuid"
# Optional if private CA:
$env:FMC_CA_FILE="C:\\path\\to\\trusted-ca.pem"
python agent.py "List devices" --live
```

TLS verification is mandatory. No insecure flag is provided. API errors propagate; avoid exposing traces in shared logs.

## Optional OpenAI analysis

Install `python -m pip install -r requirements.txt`, configure `OPENAI_API_KEY`, and authorize the transfer of sanitized device/policy names and identifiers before setting `ALLOW_EXTERNAL_LLM=yes`. Do not send live inventory to external services unless approved. No external calls occur without `--llm`.

```bash
python agent.py "Summarize this inventory" --llm
```

Model output is untrusted and must be verified. No change, deployment, policy modification, traffic analysis, health monitoring, ASA SSH integration, cloud FMC support, or approval workflow is included.

## Security

Fixed endpoint allowlist, no arbitrary URL or method selection by model, verified TLS, no redirect following, bounded inventory, sanitized fields, no write operations. The auth POST is used only to obtain a token. Live API and live LLM have not been validated. Add audit logging, robust error handling, token lifecycle management, data minimization, and human approvals before any production extension.

## Cisco references

- https://www.cisco.com/c/en/us/support/docs/security/firepower-management-center/215918-how-to-generate-authentication-token-for.html
- https://www.cisco.com/c/en/us/td/docs/security/secure-firewall/management-center/API/REST_API_config_guide/secure-firewall-management-center-rest-api-for-access-control-policy.html
