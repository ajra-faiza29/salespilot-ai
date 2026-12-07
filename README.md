# SalesPilot AI

A portfolio prototype for Slack-based sales enablement using Python, Ollama (or optional Amazon Bedrock) and MCP. Generates Excel ROI models, Word proposals and PowerPoint decks from explicit assumptions.

## Architecture

```mermaid
flowchart LR
 Slack --> Bolt --> Agent
 Agent <--> Ollama[Local Qwen3]
 Agent <--> Bedrock[Claude on Bedrock]
 Agent <--> MCP[FastMCP stdio server]
 MCP --> Research[Sample company profiles]
 MCP --> ROI[Deterministic ROI calculator]
 MCP --> Docs[Office document generators]
 Docs --> Bolt
```

## Local demo (no credentials required)

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python demo.py
python -m pytest -q
```

The demo uses a fictional company and directly invokes tools, not an LLM. Example: 20 employees, 3 hours saved weekly each, $50 hourly cost, $30,000 annual solution cost. Annual gross savings $156,000; net savings $126,000; ROI 420%. Simple payback assumes annual cost paid upfront and uniform savings. Excel recalculates formulas when opened. Sample Office files can be regenerated with the demo.

## Local AI agent (no paid API or AWS account)

Install Ollama, start the application, and run `ollama pull qwen3:8b`. After installing Python dependencies, run:

```sh
python cli.py 'Research Acme and generate a sales package using 20 employees, 3 hours saved weekly per employee, $50 hourly cost, and $30000 annual cost.'
```

The default provider is Ollama. The model selects MCP tools; Python performs the calculations and generates files. Local model integration is implemented but end-to-end testing is pending. Set LLM_PROVIDER=bedrock only if using AWS.

## Live Slack agent setup (not integration-tested)

1. Create a Slack app in a workspace you control. Enable Socket Mode, create an app token with `connections:write`, add bot scopes `app_mentions:read`, `chat:write`, `files:write`, and subscribe to the `app_mention` bot event. Install the app and invite it to a channel.
2. Keep Ollama running locally, or optionally set LLM_PROVIDER=bedrock and configure AWS credentials using the AWS CLI or an IAM role with permission to invoke your chosen Bedrock Claude model. Verify model availability in your region. Never commit credentials.
3. Copy .env.example to .env, fill in the values, then run:

```sh
set -a
source .env
set +a
python slack_app.py
```

Mention the bot: `@SalesPilot Research Acme and generate a sales package using 20 employees, 3 hours saved weekly per employee, $50 hourly cost, and $30000 annual cost.`

## Container deployment

`docker build -t salespilot .` then `docker run --env-file .env salespilot` with AWS credentials provided securely. For ECS Fargate, push the image to ECR and configure a task with a Bedrock-enabled task role, secrets from Secrets Manager, outbound internet connectivity for Slack Socket Mode and Bedrock, and CloudWatch logs. No inbound HTTP port is needed. AWS deployment has not been performed.

## Status and limitations

- Unit tests provided (rerun to verify): ROI calculations, invalid and zero savings cases, unknown company handling, and generation/readback of all three Office formats (5 tests).
- Implemented but not live-tested: Ollama tool loop, Bedrock Converse tool loop, MCP transport, Slack event handling and file uploads.
- Research uses a tiny illustrative local dataset, not live external sources. Documents use programmatic layouts, not managed enterprise templates.
- Production work remaining: durable job queue, event deduplication, authorization, retention policy, retries, monitoring, live research with citations, managed templates, and model-output evaluation suite. This is not a production-ready service.
