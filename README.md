# AI Support Agent

A cloud-native conversational AI assistant for e-commerce customer support, built with Amazon Bedrock AgentCore and the Strands Agents SDK. The application combines tool calling, retrieval-augmented generation (RAG), persistent customer context, sandboxed computation, and live web browsing through a single conversational interface.

**Maintainer:** [Meet50](https://github.com/Meetsisodiya50)

## Features

| Capability | Implementation |
| --- | --- |
| Order tracking | AgentCore Gateway, MCP, API Gateway and AWS Lambda |
| Returns and refunds | MCP-connected simulated refund and return tools |
| Product and policy queries | Amazon Bedrock Knowledge Base retrieval |
| Cross-session context | AgentCore Memory and Strands memory hooks |
| Loyalty discounts | AgentCore Code Interpreter with validated calculation results |
| Live web browsing | AgentCore Browser |

## Architecture

```mermaid
flowchart TD
    U[Customer request] --> R[AgentCore Runtime]
    R --> A[Strands Agent / Amazon Nova]
    A --> G[AgentCore Gateway / MCP]
    G --> O[API Gateway / Order Lambda]
    G --> F[Mock Refund Lambda]
    A --> K[Bedrock Knowledge Base]
    S[S3 Product Catalog] --> K
    K --> V[OpenSearch Serverless]
    A <--> M[AgentCore Memory]
    A --> C[Code Interpreter]
    A --> B[AgentCore Browser]
    R -.-> L[CloudWatch Logs]
```

See [AWS architecture](AWS_ARCHITECTURE.md) for service configuration and integration details.

## Technology stack

Python 3.13, Strands Agents SDK, Amazon Bedrock, Amazon Nova, AgentCore Runtime, Gateway, Memory, Code Interpreter, Browser, MCP, AWS Lambda, API Gateway, Amazon S3, OpenSearch Serverless, CloudWatch and GitHub Actions.

## Getting started

### Clone the repository

```bash
git clone https://github.com/Meetsisodiya50/AI-Support-Agent.git
cd AI-Support-Agent
python -m venv .venv
```

Activate the virtual environment:

```bash
# Linux / macOS
source .venv/bin/activate
```

```powershell
# Windows PowerShell
.venv\Scripts\Activate.ps1
```

### Install runtime dependencies

```bash
python -m pip install -r requirements.txt
```

### Configure AWS resources

Provision the required AgentCore Gateway, Bedrock Knowledge Base, AgentCore Memory and backend targets, and configure appropriate AWS credentials and IAM permissions. See [AWS architecture](AWS_ARCHITECTURE.md) for details.

| Environment variable | Purpose |
| --- | --- |
| `AWS_REGION` | AWS region; defaults to `us-east-1` |
| `GATEWAY_URL` | MCP Gateway endpoint |
| `KB_ID` | Bedrock Knowledge Base ID |
| `MEMORY_ID` | AgentCore Memory ID |
| `MODEL_ID` | Optional Bedrock model override |
| `SUPPORT_DEBUG_TRACES` | Optional private diagnostic traces; disabled by default |

Keep deployment identifiers and credentials out of version control. The committed `config.json` provides configuration defaults and blank resource identifiers.

### Deploy and invoke

With the Python AgentCore starter toolkit installed and the AWS resources configured:

```bash
agentcore configure -e main.py
agentcore deploy
agentcore invoke '{"prompt":"Track order ORD-001","customer_id":"CUST-123","session_id":"demo-session"}'
```

The sample uses synthetic identifiers. Keep the same customer ID across separate sessions to exercise cross-session memory. Destroy unused runtime resources with `agentcore destroy` and clean up independently provisioned services when finished to avoid unnecessary AWS charges.

## Testing

Run the offline regression suite in a virtual environment:

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python -m compileall -q main.py lambda tests
```

The tests cover source structure, configuration, calculator response validation, privacy-related behavior and mock Lambda handlers. GitHub Actions is configured to run these checks automatically. Offline tests do not verify live AWS connectivity or deployment compatibility.

The historical scenario evidence covers order tracking, returns, knowledge retrieval, memory recall, loyalty calculation and browser access. See [test evidence](TEST_EVIDENCE.md). A fresh cloud test is needed to validate subsequent application changes.

## Project structure

| Path | Purpose |
| --- | --- |
| `main.py` | Agent runtime, tool integration and memory hooks |
| `lambda/` | Mock order and refund handlers and tool schema |
| `product_catalog.txt` | Product knowledge source |
| `config.json` | Deployment configuration defaults |
| `requirements.txt` | Runtime dependencies |
| `requirements-dev.txt` | Offline test dependencies |
| `tests/` | Structural and behavioral regression tests |
| `.github/` | CI, Dependabot and contribution templates |
| `AWS_ARCHITECTURE.md` | Architecture and deployment guide |
| `REFLECTION.md` | Engineering reflection |
| `TEST_EVIDENCE.md` | Scenario validation summary |

## Security and scope

This is a sandbox customer-support prototype. Refund handlers simulate transactions and do not transfer money. Production deployment requires authenticated customer identity, authorization for order and refund operations, appropriate IAM policies, data-retention controls and additional end-to-end security testing. See [SECURITY.md](SECURITY.md).

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for repository guidelines.

This repository includes inherited starter components, mock backend fixtures and sample data. Applicable copyright notices and license terms must be retained; see [LICENSE](LICENSE). Redistribution of separately licensed materials is subject to their applicable permissions.
