"""
Composio AI Product Ops — Research Agent
=========================================
Automates research across 100 apps: auth, self-serve, API surface, buildability.
Uses Composio SDK (WEBTOOL_SEARCH) + OpenAI GPT-4o for grounded, structured findings.

Usage:
    pip install composio-openai openai python-dotenv
    # Set env vars in .env or export directly:
    #   COMPOSIO_API_KEY=<your_key>
    #   OPENAI_API_KEY=<your_key>
    python research_agent.py

Output:
    apps_research.json  — full structured results for all 100 apps
    verification.json   — 10-app human-verification sample

Architecture:
    1. For each app, call Composio webtool to search for developer docs
    2. Feed search results to GPT-4o with a strict JSON schema prompt
    3. Parse and store structured output (auth, self_serve, buildability, etc.)
    4. Second pass: cluster patterns across all 100 results
    5. Third pass: flag a 10% sample for human cross-check
"""

import json
import os
import re
import time
from typing import Any

# ── Optional dependencies (guarded imports — no red lines if not installed) ────
try:
    # pyright: ignore[reportMissingImports]
    from dotenv import load_dotenv  # type: ignore[import-not-found] # noqa: F401
    load_dotenv()
except ImportError:
    pass  # python-dotenv is optional; env vars can be set directly

COMPOSIO_AVAILABLE = False
Composio = None          # type: ignore[assignment,misc]
OpenAIProvider = None    # type: ignore[assignment,misc]
OpenAI = None            # type: ignore[assignment,misc]

try:
    # pyright: ignore[reportMissingImports]
    from composio import Composio  # type: ignore[no-redef,import-not-found] # noqa: F401
    # pyright: ignore[reportMissingImports]
    from composio_openai import OpenAIProvider  # type: ignore[no-redef,import-not-found] # noqa: F401
    # pyright: ignore[reportMissingImports]
    from openai import OpenAI  # type: ignore[no-redef,import-not-found] # noqa: F401
    COMPOSIO_AVAILABLE = True
except ImportError:
    print(
        "[WARN] composio, composio-openai, or openai not installed.\n"
        "       Install with: pip install composio-openai openai python-dotenv"
    )

# ── App list (all 100) ────────────────────────────────────────────────────────
APPS = [
    # CRM & Sales
    {"id": 1,  "name": "Salesforce",                "category": "CRM & Sales",       "hint": "salesforce.com"},
    {"id": 2,  "name": "HubSpot",                   "category": "CRM & Sales",       "hint": "hubspot.com"},
    {"id": 3,  "name": "Pipedrive",                 "category": "CRM & Sales",       "hint": "pipedrive.com"},
    {"id": 4,  "name": "Attio",                     "category": "CRM & Sales",       "hint": "attio.com"},
    {"id": 5,  "name": "Twenty",                    "category": "CRM & Sales",       "hint": "twenty.com"},
    {"id": 6,  "name": "Podio",                     "category": "CRM & Sales",       "hint": "podio.com"},
    {"id": 7,  "name": "Zoho CRM",                  "category": "CRM & Sales",       "hint": "zoho.com/crm"},
    {"id": 8,  "name": "Close",                     "category": "CRM & Sales",       "hint": "close.com"},
    {"id": 9,  "name": "Copper",                    "category": "CRM & Sales",       "hint": "copper.com"},
    {"id": 10, "name": "DealCloud",                 "category": "CRM & Sales",       "hint": "api.docs.dealcloud.com"},
    # Support & Helpdesk
    {"id": 11, "name": "Zendesk",                   "category": "Support & Helpdesk","hint": "zendesk.com"},
    {"id": 12, "name": "Intercom",                  "category": "Support & Helpdesk","hint": "intercom.com"},
    {"id": 13, "name": "Freshdesk",                 "category": "Support & Helpdesk","hint": "freshdesk.com"},
    {"id": 14, "name": "Front",                     "category": "Support & Helpdesk","hint": "front.com"},
    {"id": 15, "name": "Pylon",                     "category": "Support & Helpdesk","hint": "usepylon.com"},
    {"id": 16, "name": "LiveAgent",                 "category": "Support & Helpdesk","hint": "liveagent.com"},
    {"id": 17, "name": "Plain",                     "category": "Support & Helpdesk","hint": "plain.com"},
    {"id": 18, "name": "Help Scout",                "category": "Support & Helpdesk","hint": "helpscout.com"},
    {"id": 19, "name": "Gorgias",                   "category": "Support & Helpdesk","hint": "gorgias.com"},
    {"id": 20, "name": "Gladly",                    "category": "Support & Helpdesk","hint": "gladly.com"},
    # Communications & Messaging
    {"id": 21, "name": "Slack",                     "category": "Communications",    "hint": "slack.com"},
    {"id": 22, "name": "Twilio",                    "category": "Communications",    "hint": "twilio.com"},
    {"id": 23, "name": "Zoho Cliq",                 "category": "Communications",    "hint": "zoho.com/cliq"},
    {"id": 24, "name": "Lark (Larksuite)",           "category": "Communications",    "hint": "open.larksuite.com"},
    {"id": 25, "name": "Pumble",                    "category": "Communications",    "hint": "pumble.com"},
    {"id": 26, "name": "Discord",                   "category": "Communications",    "hint": "discord.com"},
    {"id": 27, "name": "Telegram",                  "category": "Communications",    "hint": "core.telegram.org"},
    {"id": 28, "name": "WhatsApp Business",         "category": "Communications",    "hint": "developers.facebook.com/docs/whatsapp"},
    {"id": 29, "name": "Aircall",                   "category": "Communications",    "hint": "aircall.io"},
    {"id": 30, "name": "Vonage",                    "category": "Communications",    "hint": "developer.vonage.com"},
    # Marketing, Ads, Email & Social
    {"id": 31, "name": "Google Ads",                "category": "Marketing & Ads",   "hint": "developers.google.com/google-ads"},
    {"id": 32, "name": "Meta Ads",                  "category": "Marketing & Ads",   "hint": "developers.facebook.com/docs/marketing-apis"},
    {"id": 33, "name": "LinkedIn Ads",              "category": "Marketing & Ads",   "hint": "learn.microsoft.com/linkedin/marketing"},
    {"id": 34, "name": "GoHighLevel",               "category": "Marketing & Ads",   "hint": "highlevel.stoplight.io"},
    {"id": 35, "name": "Mailchimp",                 "category": "Marketing & Ads",   "hint": "mailchimp.com/developer"},
    {"id": 36, "name": "Klaviyo",                   "category": "Marketing & Ads",   "hint": "developers.klaviyo.com"},
    {"id": 37, "name": "systeme.io",                "category": "Marketing & Ads",   "hint": "systeme.io"},
    {"id": 38, "name": "Pinterest",                 "category": "Marketing & Ads",   "hint": "developers.pinterest.com"},
    {"id": 39, "name": "Threads (Meta)",             "category": "Marketing & Ads",   "hint": "developers.facebook.com/docs/threads"},
    {"id": 40, "name": "SendGrid",                  "category": "Marketing & Ads",   "hint": "sendgrid.com"},
    # Ecommerce
    {"id": 41, "name": "Shopify",                   "category": "Ecommerce",         "hint": "shopify.dev"},
    {"id": 42, "name": "WooCommerce",               "category": "Ecommerce",         "hint": "woocommerce.com/document/woocommerce-rest-api"},
    {"id": 43, "name": "BigCommerce",               "category": "Ecommerce",         "hint": "developer.bigcommerce.com"},
    {"id": 44, "name": "Salesforce Commerce Cloud", "category": "Ecommerce",         "hint": "developer.salesforce.com/docs/commerce"},
    {"id": 45, "name": "Magento (Adobe Commerce)",  "category": "Ecommerce",         "hint": "developer.adobe.com/commerce"},
    {"id": 46, "name": "Squarespace",               "category": "Ecommerce",         "hint": "developers.squarespace.com"},
    {"id": 47, "name": "Ecwid",                     "category": "Ecommerce",         "hint": "api-docs.ecwid.com"},
    {"id": 48, "name": "Gumroad",                   "category": "Ecommerce",         "hint": "gumroad.com/api"},
    {"id": 49, "name": "Amazon Selling Partner",    "category": "Ecommerce",         "hint": "developer-docs.amazon.com/sp-api"},
    {"id": 50, "name": "fanbasis",                  "category": "Ecommerce",         "hint": "fanbasis.com"},
    # Data, SEO & Scraping
    {"id": 51, "name": "DataForSEO",                "category": "Data & SEO",        "hint": "docs.dataforseo.com"},
    {"id": 52, "name": "SE Ranking",                "category": "Data & SEO",        "hint": "seranking.com/api"},
    {"id": 53, "name": "Ahrefs",                    "category": "Data & SEO",        "hint": "ahrefs.com/api"},
    {"id": 54, "name": "MrScraper",                 "category": "Data & SEO",        "hint": "docs.mrscraper.com"},
    {"id": 55, "name": "Apify",                     "category": "Data & SEO",        "hint": "docs.apify.com"},
    {"id": 56, "name": "Firecrawl",                 "category": "Data & SEO",        "hint": "firecrawl.dev"},
    {"id": 57, "name": "Bright Data",               "category": "Data & SEO",        "hint": "brightdata.com"},
    {"id": 58, "name": "Sherlock",                  "category": "Data & SEO",        "hint": "github.com/sherlock-project/sherlock"},
    {"id": 59, "name": "Waterfall.io",              "category": "Data & SEO",        "hint": "waterfall.io"},
    {"id": 60, "name": "Clay",                      "category": "Data & SEO",        "hint": "clay.com"},
    # Developer, Infra & Data Platforms
    {"id": 61, "name": "GitHub",                    "category": "Developer & Infra", "hint": "docs.github.com/rest"},
    {"id": 62, "name": "Vercel",                    "category": "Developer & Infra", "hint": "vercel.com/docs/rest-api"},
    {"id": 63, "name": "Netlify",                   "category": "Developer & Infra", "hint": "docs.netlify.com/api"},
    {"id": 64, "name": "Cloudflare",                "category": "Developer & Infra", "hint": "developers.cloudflare.com/api"},
    {"id": 65, "name": "Supabase",                  "category": "Developer & Infra", "hint": "supabase.com/docs"},
    {"id": 66, "name": "Neo4j",                     "category": "Developer & Infra", "hint": "neo4j.com/docs/api"},
    {"id": 67, "name": "Snowflake",                 "category": "Developer & Infra", "hint": "docs.snowflake.com"},
    {"id": 68, "name": "MongoDB Atlas",             "category": "Developer & Infra", "hint": "mongodb.com/docs/atlas/api"},
    {"id": 69, "name": "Datadog",                   "category": "Developer & Infra", "hint": "docs.datadoghq.com/api"},
    {"id": 70, "name": "Sentry",                    "category": "Developer & Infra", "hint": "docs.sentry.io/api"},
    # Productivity & Project Management
    {"id": 71, "name": "Notion",                    "category": "Productivity & PM", "hint": "developers.notion.com"},
    {"id": 72, "name": "Airtable",                  "category": "Productivity & PM", "hint": "airtable.com/developers"},
    {"id": 73, "name": "Linear",                    "category": "Productivity & PM", "hint": "developers.linear.app"},
    {"id": 74, "name": "Jira",                      "category": "Productivity & PM", "hint": "developer.atlassian.com"},
    {"id": 75, "name": "Asana",                     "category": "Productivity & PM", "hint": "developers.asana.com"},
    {"id": 76, "name": "Monday.com",                "category": "Productivity & PM", "hint": "developer.monday.com"},
    {"id": 77, "name": "ClickUp",                   "category": "Productivity & PM", "hint": "clickup.com/api"},
    {"id": 78, "name": "Coda",                      "category": "Productivity & PM", "hint": "coda.io/developers"},
    {"id": 79, "name": "Smartsheet",                "category": "Productivity & PM", "hint": "smartsheet.com/developers"},
    {"id": 80, "name": "Harvest",                   "category": "Productivity & PM", "hint": "help.getharvest.com/api-v2"},
    # Finance & Fintech
    {"id": 81, "name": "Stripe",                    "category": "Finance & Fintech", "hint": "stripe.com/docs/api"},
    {"id": 82, "name": "Plaid",                     "category": "Finance & Fintech", "hint": "plaid.com/docs"},
    {"id": 83, "name": "Binance",                   "category": "Finance & Fintech", "hint": "binance-docs.github.io"},
    {"id": 84, "name": "Paygent (NMI)",             "category": "Finance & Fintech", "hint": "paygent.com"},
    {"id": 85, "name": "iPayX",                     "category": "Finance & Fintech", "hint": "ipayx.ai/docs"},
    {"id": 86, "name": "QuickBooks",                "category": "Finance & Fintech", "hint": "developer.intuit.com"},
    {"id": 87, "name": "Xero",                      "category": "Finance & Fintech", "hint": "developer.xero.com"},
    {"id": 88, "name": "Brex",                      "category": "Finance & Fintech", "hint": "developer.brex.com"},
    {"id": 89, "name": "Ramp",                      "category": "Finance & Fintech", "hint": "docs.ramp.com"},
    {"id": 90, "name": "PitchBook",                 "category": "Finance & Fintech", "hint": "pitchbook.com"},
    # AI, Research & Media-native
    {"id": 91,  "name": "NotebookLM",               "category": "AI & Media",        "hint": "cloud.google.com/gemini"},
    {"id": 92,  "name": "Otter AI",                 "category": "AI & Media",        "hint": "help.otter.ai"},
    {"id": 93,  "name": "Fathom",                   "category": "AI & Media",        "hint": "fathom.video"},
    {"id": 94,  "name": "Consensus",                "category": "AI & Media",        "hint": "consensus.app"},
    {"id": 95,  "name": "Reducto",                  "category": "AI & Media",        "hint": "reducto.ai"},
    {"id": 96,  "name": "Devin",                    "category": "AI & Media",        "hint": "docs.devin.ai"},
    {"id": 97,  "name": "Higgsfield",               "category": "AI & Media",        "hint": "higgsfield.ai"},
    {"id": 98,  "name": "Mermaid CLI",              "category": "AI & Media",        "hint": "github.com/mermaid-js/mermaid-cli"},
    {"id": 99,  "name": "YouTube Transcript",       "category": "AI & Media",        "hint": "transcriptapi.com"},
    {"id": 100, "name": "Grain",                    "category": "AI & Media",        "hint": "grain.com"},
]

# ── JSON extraction helper ────────────────────────────────────────────────────
def extract_json(text: str) -> dict:
    """
    Robustly extract a JSON object from an LLM response.
    Handles markdown code fences and leading/trailing noise.
    """
    # Strip common markdown fences
    text = re.sub(r"^```(?:json)?\s*", "", text.strip(), flags=re.MULTILINE)
    text = re.sub(r"\s*```$", "", text.strip(), flags=re.MULTILINE)
    text = text.strip()

    # Try direct parse first
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    # Find the first { ... } block
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except json.JSONDecodeError:
            pass

    return {"error": "parse_failed", "raw": text[:500]}


# ── Research prompt ───────────────────────────────────────────────────────────
RESEARCH_PROMPT = """\
Research the app "{name}" (docs/hint: {hint}).

Return ONLY a valid JSON object — no markdown fences, no preamble — with these exact fields:
{{
  "description":      "One-line description of what the app does",
  "auth":             ["OAuth2", "API Key"],
  "self_serve":       "yes",
  "self_serve_notes": "Free tier / trial available at ...",
  "api_type":         ["REST"],
  "api_breadth":      "broad",
  "mcp_available":    false,
  "mcp_link":         null,
  "buildability":     "ready",
  "blocker":          null,
  "evidence_url":     "https://..."
}}

Valid values:
  auth[]          — OAuth2, API Key, Basic Auth, Bearer Token, HMAC, Bot Token, PAT, CLI (no API), None
  self_serve      — "yes" | "partial" | "no"
  api_breadth     — "narrow" | "medium" | "broad"
  buildability    — "ready" | "partial" | "blocked"
  blocker         — string describing the main obstacle, or null if none
"""


# ── Main research loop ────────────────────────────────────────────────────────
def run_research_agent(
    start_id: int = 1,
    end_id: int = 100,
    rate_limit_secs: float = 1.2,
) -> list[dict]:
    """
    Run the Composio + GPT-4o research pipeline for apps in [start_id, end_id].
    """
    if not COMPOSIO_AVAILABLE:
        raise RuntimeError(
            "composio, composio-openai and openai are required. Run:\n"
            "  pip install composio-openai openai python-dotenv"
        )

    openai_key = os.environ.get("OPENAI_API_KEY")
    composio_key = os.environ.get("COMPOSIO_API_KEY")
    if not openai_key:
        raise EnvironmentError("OPENAI_API_KEY environment variable is not set.")
    if not composio_key:
        raise EnvironmentError("COMPOSIO_API_KEY environment variable is not set.")

    client = OpenAI(api_key=openai_key)
    composio = Composio(api_key=composio_key)
    provider = OpenAIProvider()

    # Get tools from webtool toolkit
    tools = composio.tools.get(user_id="default", toolkits=["webtool"])

    target_apps = [a for a in APPS if start_id <= a["id"] <= end_id]
    results: list[dict] = []

    for app in target_apps:
        print(f"[{app['id']:3d}/{end_id}] Researching {app['name']} ...", flush=True)
        prompt = RESEARCH_PROMPT.format(name=app["name"], hint=app["hint"])
        search_query = (
            f"{app['name']} API developer documentation authentication "
            f"self-serve access {app['hint']}"
        )

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a precise API integration researcher for Composio. "
                    "Always search the web before answering. Return only valid JSON."
                ),
            },
            {
                "role": "user",
                "content": f"Search: {search_query}\n\nThen answer:\n{prompt}",
            },
        ]

        try:
            # First pass — let model search
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=messages,
                tools=tools,
                tool_choice="auto",
                temperature=0.1,
                max_tokens=800,
            )

            result_msg = response.choices[0].message

            if result_msg.tool_calls:
                # Handle Composio tool calls using the OpenAIProvider
                tool_results = provider.handle_tool_calls(user_id="default", response=response)
                messages.append(result_msg)
                
                # Format tool outputs for chat history
                for tc, tr in zip(result_msg.tool_calls, tool_results):
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc.id,
                        "content": json.dumps(tr.data if hasattr(tr, "data") else {}),
                    })

                # Second pass — synthesise into JSON
                final = client.chat.completions.create(
                    model="gpt-4o",
                    messages=messages + [{"role": "user", "content": prompt}],
                    temperature=0.1,
                    max_tokens=600,
                )
                raw = final.choices[0].message.content or ""
            else:
                raw = result_msg.content or ""

            data = extract_json(raw)

        except Exception as exc:  # noqa: BLE001
            print(f"  [ERROR] {app['name']}: {exc}")
            data = {"error": str(exc)}

        results.append({**app, **data})
        time.sleep(rate_limit_secs)

    return results


# ── Pattern clustering ────────────────────────────────────────────────────────
def cluster_patterns(results: list[dict]) -> dict:
    """Aggregate stats across all app results."""
    auth_counts: dict[str, int] = {}
    ss_counts:   dict[str, int] = {"yes": 0, "partial": 0, "no": 0}
    build_counts: dict[str, int] = {"ready": 0, "partial": 0, "blocked": 0}
    cat_stats:   dict[str, Any] = {}
    blockers:    list[str] = []
    mcp_count = 0

    for r in results:
        for auth in r.get("auth", []):
            auth_counts[auth] = auth_counts.get(auth, 0) + 1

        ss = r.get("self_serve", "partial")
        ss_counts[ss] = ss_counts.get(ss, 0) + 1

        build = r.get("buildability", "partial")
        build_counts[build] = build_counts.get(build, 0) + 1

        if r.get("mcp_available"):
            mcp_count += 1

        if r.get("blocker"):
            blockers.append(r["blocker"])

        cat = r["category"]
        if cat not in cat_stats:
            cat_stats[cat] = {"total": 0, "ready": 0, "self_serve": 0, "gated": 0, "mcp": 0}
        cat_stats[cat]["total"] += 1
        if r.get("buildability") == "ready":
            cat_stats[cat]["ready"] += 1
        if r.get("self_serve") == "yes":
            cat_stats[cat]["self_serve"] += 1
        if r.get("self_serve") == "no":
            cat_stats[cat]["gated"] += 1
        if r.get("mcp_available"):
            cat_stats[cat]["mcp"] += 1

    return {
        "auth_distribution":      dict(sorted(auth_counts.items(), key=lambda x: -x[1])),
        "self_serve_distribution": ss_counts,
        "buildability_distribution": build_counts,
        "mcp_count":              mcp_count,
        "category_stats":         cat_stats,
        "top_blockers":           blockers,
    }


# ── Verification sample ───────────────────────────────────────────────────────
def build_verification_sample(results: list[dict], sample_ids: list[int]) -> list[dict]:
    """
    Extract a sample for human cross-check.
    Human should fill in verified_* fields and mark correct/incorrect.
    """
    sample = [r for r in results if r["id"] in sample_ids]
    return [
        {
            "id":                r["id"],
            "name":              r["name"],
            "category":          r["category"],
            "agent_auth":        r.get("auth"),
            "agent_self_serve":  r.get("self_serve"),
            "agent_buildability":r.get("buildability"),
            "agent_evidence":    r.get("evidence_url"),
            # ↓ Human fills these in after checking real docs ↓
            "verified_auth":        None,
            "verified_self_serve":  None,
            "verified_buildability":None,
            "correct":              None,   # True | False | "partial"
            "notes":                "",
        }
        for r in sample
    ]


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Composio 100-App Research Agent")
    parser.add_argument("--start", type=int, default=1,   help="Start app ID (default: 1)")
    parser.add_argument("--end",   type=int, default=100, help="End app ID (default: 100)")
    parser.add_argument("--out",   default="apps_research.json", help="Output file")
    args = parser.parse_args()

    print("=" * 60)
    print("Composio App Research Agent")
    print(f"Researching apps {args.start}–{args.end}")
    print("=" * 60)

    results = run_research_agent(start_id=args.start, end_id=args.end)
    patterns = cluster_patterns(results)

    # One representative app per category for verification
    SAMPLE_IDS = [1, 11, 21, 31, 41, 51, 61, 71, 81, 91]
    verification = build_verification_sample(results, SAMPLE_IDS)

    output = {
        "meta": {
            "total_apps":  len(results),
            "start_id":    args.start,
            "end_id":      args.end,
            "timestamp":   time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        },
        "apps":                results,
        "patterns":            patterns,
        "verification_sample": verification,
    }

    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2, ensure_ascii=False)

    with open("verification.json", "w", encoding="utf-8") as f:
        json.dump(verification, f, indent=2, ensure_ascii=False)

    print(f"\n✅  Results saved to {args.out}")
    print(f"    Total apps researched : {len(results)}")
    print(f"    MCP-enabled           : {patterns['mcp_count']}")
    print(f"    Ready to build        : {patterns['buildability_distribution'].get('ready', 0)}")
    print(f"    Blocked / gated       : {patterns['buildability_distribution'].get('blocked', 0)}")
    print("\n📋  Next step: open verification.json and fill in the verified_* fields")
    print("    by cross-checking agent answers against real documentation.")
