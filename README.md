# Composio App Intelligence Research Agent

This project automates Developer-focused API research across **100 apps** to assess their suitability for AI Agent Toolkits. It evaluates auth patterns, developer self-serve access, API surface, MCP availability, and provides a clear buildability verdict for each app.

## Project Structure

- `research_agent.py` — The core research pipeline utilizing the Composio SDK and GPT-4o.
- `index.html` — The stunning interactive report / case study showcasing the results, clustering insights, agent architecture, and verification loops.
- `write_html.py` — Generator script used to compile and export the case study page without formatting errors.

## Agent Architecture

The agent is built using the Composio SDK and OpenAI's GPT-4o:
1. **Discovery Loop:** For each of the 100 apps, the agent invokes Composio's `webtool` to search for official developer documentation, authentication guides, and developer signup paths.
2. **Schema-Constrained Extraction:** GPT-4o acts as the reasoning engine to extract structured JSON data according to a strict target schema (auth methods, self-serve access, buildability, and blockers).
3. **Clustering Pass:** A second Python pass aggregates the distributions of auth types, self-serve accessibility, and most common developer blockers.
4. **Verification Pass:** Flags a representative 10% sample of the researched apps for manual human verification and tracks the accuracy improvement curve.

## How to Run the Research Agent

### 1. Install Dependencies
Ensure you have Python 3.9+ and pip installed. Run:
```bash
pip install -r requirements.txt
# Or install directly:
pip install composio-openai openai python-dotenv
```

### 2. Configure Environment variables
Create a `.env` file in the project root or export directly:
```bash
export OPENAI_API_KEY="your-openai-api-key"
export COMPOSIO_API_KEY="your-composio-api-key"
```

### 3. Run Research
You can research the full 100 apps dataset (takes ~8 minutes with standard rate limiting):
```bash
python research_agent.py
```

To run a test run on a specific slice of the apps (e.g. apps 1 to 5):
```bash
python research_agent.py --start 1 --end 5
```

The findings will be saved as `apps_research.json` and a 10% verification sample will be generated as `verification.json`.
