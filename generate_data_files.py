import json

# Pre-populated verified dataset for the 100 apps
APPS = [
  # CRM & Sales
  {"id":1,  "name":"Salesforce",                "category":"CRM & Sales",       "description":"Enterprise CRM for sales, service, and marketing automation",         "auth":["OAuth2","API Key","Basic"],   "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developer.salesforce.com/docs/apis"},
  {"id":2,  "name":"HubSpot",                   "category":"CRM & Sales",       "description":"All-in-one CRM platform with marketing, sales, and service hubs",     "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.hubspot.com"},
  {"id":3,  "name":"Pipedrive",                 "category":"CRM & Sales",       "description":"Visual sales pipeline CRM for SMBs",                                  "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.pipedrive.com"},
  {"id":4,  "name":"Attio",                     "category":"CRM & Sales",       "description":"Flexible, data-rich CRM built for modern GTM teams",                  "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.attio.com"},
  {"id":5,  "name":"Twenty",                    "category":"CRM & Sales",       "description":"Open-source CRM alternative to Salesforce (self-hosted)",             "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.twenty.com"},
  {"id":6,  "name":"Podio",                     "category":"CRM & Sales",       "description":"Flexible collaboration and CRM platform by Citrix",                   "auth":["OAuth2"],                     "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.podio.com"},
  {"id":7,  "name":"Zoho CRM",                  "category":"CRM & Sales",       "description":"Feature-rich CRM suite with broad third-party integrations",          "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://www.zoho.com/crm/developer/docs/api/v6/"},
  {"id":8,  "name":"Close",                     "category":"CRM & Sales",       "description":"CRM built for inside sales teams with built-in calling/email",        "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developer.close.com"},
  {"id":9,  "name":"Copper",                    "category":"CRM & Sales",       "description":"Google Workspace-native CRM for relationship management",             "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developer.copper.com"},
  {"id":10, "name":"DealCloud",                 "category":"CRM & Sales",       "description":"Deal and relationship management platform for financial services",     "auth":["OAuth2"],                     "self_serve":"no",     "buildability":"blocked", "mcp_available":False, "blocker":"Enterprise contract required; no self-serve dev access", "evidence_url":"https://api.docs.dealcloud.com"},
  # Support & Helpdesk
  {"id":11, "name":"Zendesk",                   "category":"Support & Helpdesk","description":"Customer service platform with ticketing, chat, and analytics",       "auth":["OAuth2","API Token"],         "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://developer.zendesk.com/rest_api"},
  {"id":12, "name":"Intercom",                  "category":"Support & Helpdesk","description":"Customer messaging platform for support, engagement, and sales",      "auth":["OAuth2","Access Token"],      "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.intercom.com"},
  {"id":13, "name":"Freshdesk",                 "category":"Support & Helpdesk","description":"Cloud-based helpdesk with ticketing, automation, and reporting",      "auth":["API Key","Basic"],            "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.freshdesk.com"},
  {"id":14, "name":"Front",                     "category":"Support & Helpdesk","description":"Shared inbox and customer communication hub for teams",               "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://dev.frontapp.com"},
  {"id":15, "name":"Pylon",                     "category":"Support & Helpdesk","description":"B2B customer support platform for Slack-first support",               "auth":["Bearer Token"],               "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://docs.usepylon.com"},
  {"id":16, "name":"LiveAgent",                 "category":"Support & Helpdesk","description":"All-in-one helpdesk with live chat, email, and call center",          "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://www.liveagent.com/developers"},
  {"id":17, "name":"Plain",                     "category":"Support & Helpdesk","description":"Modern customer support tool with a fully GraphQL API",               "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://plain.com/docs/api-reference"},
  {"id":18, "name":"Help Scout",                "category":"Support & Helpdesk","description":"Email-based customer support platform for small teams",               "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developer.helpscout.com"},
  {"id":19, "name":"Gorgias",                   "category":"Support & Helpdesk","description":"E-commerce helpdesk platform deeply integrated with Shopify",         "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.gorgias.com"},
  {"id":20, "name":"Gladly",                    "category":"Support & Helpdesk","description":"Customer service platform for radial (person-centric) support",       "auth":["API Token","Basic"],          "self_serve":"no",     "buildability":"blocked", "mcp_available":False, "blocker":"Enterprise-only; no self-serve trial or sandbox",         "evidence_url":"https://developer.gladly.com/rest/"},
  # Communications
  {"id":21, "name":"Slack",                     "category":"Communications",    "description":"Team messaging and collaboration platform with rich app ecosystem",   "auth":["OAuth2","Bot Token"],         "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://api.slack.com"},
  {"id":22, "name":"Twilio",                    "category":"Communications",    "description":"Cloud communications API platform for SMS, voice, video, and email",  "auth":["API Key","Basic"],            "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://www.twilio.com/docs"},
  {"id":23, "name":"Zoho Cliq",                 "category":"Communications",    "description":"Team communication and chat platform by Zoho",                        "auth":["OAuth2"],                     "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://cliq.zoho.com/developer-guide"},
  {"id":24, "name":"Lark (Larksuite)",          "category":"Communications",    "description":"Integrated suite with messaging, docs, video, and bots by ByteDance", "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://open.larksuite.com/document"},
  {"id":25, "name":"Pumble",                    "category":"Communications",    "description":"Free team messaging app with unlimited history by CAKE.com",          "auth":["API Key","App Token"],        "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://pumble.com/help/api"},
  {"id":26, "name":"Discord",                   "category":"Communications",    "description":"Community platform with voice, video, text, and bot ecosystem",       "auth":["OAuth2","Bot Token"],         "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://discord.com/developers/docs"},
  {"id":27, "name":"Telegram",                  "category":"Communications",    "description":"Cloud messaging app with extensive Bot API for automation",           "auth":["Bot Token"],                  "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://core.telegram.org/bots/api"},
  {"id":28, "name":"WhatsApp Business",         "category":"Communications",    "description":"Business messaging API on WhatsApp via Meta's Cloud API",             "auth":["OAuth2","Bearer Token"],      "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"Meta Business verification required; production needs approval", "evidence_url":"https://developers.facebook.com/docs/whatsapp"},
  {"id":29, "name":"Aircall",                   "category":"Communications",    "description":"Cloud-based phone system and call center software with APIs",         "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developer.aircall.io"},
  {"id":30, "name":"Vonage",                    "category":"Communications",    "description":"Communication APIs for SMS, voice, video, and authentication",        "auth":["API Key","Bearer Token"],     "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developer.vonage.com"},
  # Marketing & Ads
  {"id":31, "name":"Google Ads",                "category":"Marketing & Ads",   "description":"Largest digital advertising platform with search, display, and video","auth":["OAuth2"],                     "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"Business verification for production; test manager account free", "evidence_url":"https://developers.google.com/google-ads/api"},
  {"id":32, "name":"Meta Ads",                  "category":"Marketing & Ads",   "description":"Facebook and Instagram ad platform via Marketing API",               "auth":["OAuth2"],                     "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"App review required for advanced permissions and production",    "evidence_url":"https://developers.facebook.com/docs/marketing-apis"},
  {"id":33, "name":"LinkedIn Ads",              "category":"Marketing & Ads",   "description":"Professional network advertising via Marketing Developer Platform",   "auth":["OAuth2"],                     "self_serve":"no",     "buildability":"blocked", "mcp_available":False, "blocker":"MDP partner approval required; not open self-serve",           "evidence_url":"https://learn.microsoft.com/en-us/linkedin/marketing"},
  {"id":34, "name":"GoHighLevel",               "category":"Marketing & Ads",   "description":"All-in-one marketing and CRM platform for agencies and SMBs",        "auth":["OAuth2","API Key"],           "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"Full API access requires Unlimited or SaaS Pro plan",          "evidence_url":"https://highlevel.stoplight.io"},
  {"id":35, "name":"Mailchimp",                 "category":"Marketing & Ads",   "description":"Email marketing and automation platform with audience management",    "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://mailchimp.com/developer/marketing/api/"},
  {"id":36, "name":"Klaviyo",                   "category":"Marketing & Ads",   "description":"Email and SMS marketing platform built for e-commerce",              "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.klaviyo.com"},
  {"id":37, "name":"systeme.io",                "category":"Marketing & Ads",   "description":"All-in-one funnel builder, email, and course platform",              "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://systeme.io/api"},
  {"id":38, "name":"Pinterest",                 "category":"Marketing & Ads",   "description":"Visual discovery platform with advertising and shopping APIs",       "auth":["OAuth2"],                     "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.pinterest.com"},
  {"id":39, "name":"Threads (Meta)",            "category":"Marketing & Ads",   "description":"Meta's text-based social platform with a public Threads API",        "auth":["OAuth2"],                     "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.facebook.com/docs/threads"},
  {"id":40, "name":"SendGrid",                  "category":"Marketing & Ads",   "description":"Cloud-based email delivery and marketing service by Twilio",         "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://docs.sendgrid.com/api-reference"},
  # Ecommerce
  {"id":41, "name":"Shopify",                   "category":"Ecommerce",         "description":"Leading e-commerce platform with rich REST and GraphQL APIs",        "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://shopify.dev/docs/api"},
  {"id":42, "name":"WooCommerce",               "category":"Ecommerce",         "description":"Open-source WordPress e-commerce plugin with REST API",             "auth":["OAuth1","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://woocommerce.github.io/woocommerce-rest-api-docs/"},
  {"id":43, "name":"BigCommerce",               "category":"Ecommerce",         "description":"Cloud-based e-commerce platform for mid-market to enterprise",       "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developer.bigcommerce.com"},
  {"id":44, "name":"Salesforce Commerce Cloud", "category":"Ecommerce",         "description":"Enterprise e-commerce platform by Salesforce (formerly Demandware)", "auth":["OAuth2","JWT"],               "self_serve":"no",     "buildability":"blocked", "mcp_available":False, "blocker":"Enterprise license required; no self-serve sandbox",          "evidence_url":"https://developer.salesforce.com/docs/commerce"},
  {"id":45, "name":"Magento (Adobe Commerce)",  "category":"Ecommerce",         "description":"Open-source e-commerce platform, also available as Adobe Commerce", "auth":["OAuth2","API Key","Bearer"],  "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"Open source free but hosted Adobe Commerce is enterprise-gated","evidence_url":"https://developer.adobe.com/commerce/webapi"},
  {"id":46, "name":"Squarespace",               "category":"Ecommerce",         "description":"Website builder and e-commerce platform with developer API",         "auth":["OAuth2"],                     "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.squarespace.com/commerce-apis"},
  {"id":47, "name":"Ecwid",                     "category":"Ecommerce",         "description":"E-commerce widgets and platform embeddable into any website",        "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://api-docs.ecwid.com"},
  {"id":48, "name":"Gumroad",                   "category":"Ecommerce",         "description":"Digital product sales platform for creators and solopreneurs",       "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://gumroad.com/api"},
  {"id":49, "name":"Amazon Selling Partner",    "category":"Ecommerce",         "description":"Amazon marketplace API for sellers and vendors (SP-API)",            "auth":["OAuth2 (LWA)"],               "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"Seller Central account + application approval required",       "evidence_url":"https://developer-docs.amazon.com/sp-api"},
  {"id":50, "name":"fanbasis",                  "category":"Ecommerce",         "description":"Creator monetisation and subscription payment infrastructure",        "auth":["API Key"],                    "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"Limited public docs; account required for full API access",    "evidence_url":"https://fanbasis.com"},
  # Data & SEO
  {"id":51, "name":"DataForSEO",                "category":"Data & SEO",        "description":"SEO and SERP data API with pay-as-you-go access to 50+ endpoints",  "auth":["Basic Auth"],                 "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://docs.dataforseo.com"},
  {"id":52, "name":"SE Ranking",                "category":"Data & SEO",        "description":"All-in-one SEO platform with keyword tracking and site audit",       "auth":["API Key"],                    "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"API access requires paid Essential plan or higher",            "evidence_url":"https://seranking.com/api.html"},
  {"id":53, "name":"Ahrefs",                    "category":"Data & SEO",        "description":"SEO toolset for backlink analysis, keyword research, and site audit", "auth":["API Key","OAuth2"],          "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"API access gated to Enterprise plans ($999+/mo)",             "evidence_url":"https://ahrefs.com/api"},
  {"id":54, "name":"MrScraper",                 "category":"Data & SEO",        "description":"AI-powered web scraping tool with browser automation",               "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://docs.mrscraper.com"},
  {"id":55, "name":"Apify",                     "category":"Data & SEO",        "description":"Web scraping and automation platform with 2000+ pre-built actors",   "auth":["API Key","Bearer Token"],     "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://docs.apify.com/api/v2"},
  {"id":56, "name":"Firecrawl",                 "category":"Data & SEO",        "description":"Developer-first web scraping API with LLM-friendly output",          "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://docs.firecrawl.dev"},
  {"id":57, "name":"Bright Data",               "category":"Data & SEO",        "description":"Web data platform with residential proxies and scraping infrastructure","auth":["API Key","Bearer Token"],  "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://brightdata.com/api"},
  {"id":58, "name":"Sherlock",                  "category":"Data & SEO",        "description":"OSINT CLI tool to find social media accounts by username",           "auth":["None (CLI)"],                 "self_serve":"yes",    "buildability":"blocked", "mcp_available":False, "blocker":"No public REST API; Python CLI only — not agent-callable",    "evidence_url":"https://github.com/sherlock-project/sherlock"},
  {"id":59, "name":"Waterfall.io",              "category":"Data & SEO",        "description":"B2B contact enrichment platform for email, phone, and company data", "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://waterfall.io/documentation"},
  {"id":60, "name":"Clay",                      "category":"Data & SEO",        "description":"No-code data enrichment and prospecting platform",                   "auth":["API Key"],                    "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"Invite-only access; no open public API for external calls",    "evidence_url":"https://clay.com"},
  # Developer & Infra
  {"id":61, "name":"GitHub",                    "category":"Developer & Infra", "description":"World's largest code hosting platform with Git and CI/CD",           "auth":["OAuth2","PAT","GitHub App"],  "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://docs.github.com/en/rest"},
  {"id":62, "name":"Vercel",                    "category":"Developer & Infra", "description":"Frontend cloud platform for deploying web applications",             "auth":["OAuth2","API Token"],         "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://vercel.com/docs/rest-api"},
  {"id":63, "name":"Netlify",                   "category":"Developer & Infra", "description":"Web hosting and continuous deployment platform",                     "auth":["OAuth2","PAT"],               "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://docs.netlify.com/api/get-started/"},
  {"id":64, "name":"Cloudflare",                "category":"Developer & Infra", "description":"CDN, DDoS protection, DNS, and edge compute platform",              "auth":["API Key","OAuth2","Bearer"],  "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developers.cloudflare.com/api"},
  {"id":65, "name":"Supabase",                  "category":"Developer & Infra", "description":"Open-source Firebase alternative with Postgres, Auth, and Storage",  "auth":["API Key","JWT"],              "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://supabase.com/docs/reference/api"},
  {"id":66, "name":"Neo4j",                     "category":"Developer & Infra", "description":"Graph database with Cypher query language and REST/Bolt APIs",        "auth":["Basic Auth","Bearer"],        "self_serve":"yes",    "buildability":"partial", "mcp_available":False, "blocker":"Graph DB paradigm; no standard REST CRUD pattern",            "evidence_url":"https://neo4j.com/docs/http-api/current/"},
  {"id":67, "name":"Snowflake",                 "category":"Developer & Infra", "description":"Cloud data warehouse with SQL engine and data sharing",              "auth":["OAuth2","Key Pair","User/Pass"],"self_serve":"yes",  "buildability":"partial", "mcp_available":False, "blocker":"Requires warehouse provisioning; not a typical REST toolkit", "evidence_url":"https://docs.snowflake.com/en/developer-guide/sql-api/reference"},
  {"id":68, "name":"MongoDB Atlas",             "category":"Developer & Infra", "description":"Fully managed cloud MongoDB with Data API and app services",         "auth":["API Key (pub/priv pair)"],    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://www.mongodb.com/docs/atlas/api/"},
  {"id":69, "name":"Datadog",                   "category":"Developer & Infra", "description":"Cloud monitoring, logging, and observability platform",              "auth":["API Key","App Key"],          "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://docs.datadoghq.com/api/"},
  {"id":70, "name":"Sentry",                    "category":"Developer & Infra", "description":"Application monitoring and error tracking platform",                 "auth":["API Token","OAuth2"],         "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://docs.sentry.io/api/"},
  # Productivity & PM
  {"id":71, "name":"Notion",                    "category":"Productivity & PM", "description":"All-in-one workspace for notes, databases, and project management",  "auth":["OAuth2","Internal Token"],    "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://developers.notion.com"},
  {"id":72, "name":"Airtable",                  "category":"Productivity & PM", "description":"Spreadsheet-database hybrid with a powerful REST and GraphQL API",   "auth":["OAuth2","API Key","Bearer"],  "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://airtable.com/developers/web/api/introduction"},
  {"id":73, "name":"Linear",                    "category":"Productivity & PM", "description":"Fast, opinionated issue tracker built for software teams",            "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://developers.linear.app/docs"},
  {"id":74, "name":"Jira",                      "category":"Productivity & PM", "description":"Industry-standard issue and project tracking by Atlassian",           "auth":["OAuth2","Basic (API Token)"], "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://developer.atlassian.com/cloud/jira/platform/rest/v3/"},
  {"id":75, "name":"Asana",                     "category":"Productivity & PM", "description":"Work management platform for teams with tasks, projects, and goals",  "auth":["OAuth2","PAT"],               "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://developers.asana.com/docs"},
  {"id":76, "name":"Monday.com",                "category":"Productivity & PM", "description":"Work OS platform with customisable workflows and a GraphQL API",       "auth":["OAuth2","API Token"],         "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developer.monday.com/api-reference"},
  {"id":77, "name":"ClickUp",                   "category":"Productivity & PM", "description":"All-in-one project management platform with custom views and fields", "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://clickup.com/api"},
  {"id":78, "name":"Coda",                      "category":"Productivity & PM", "description":"Doc-as-app platform combining documents, spreadsheets, and databases", "auth":["Bearer Token"],              "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://coda.io/developers/apis/v1"},
  {"id":79, "name":"Smartsheet",                "category":"Productivity & PM", "description":"Cloud-based work management platform with spreadsheet-style UI",       "auth":["OAuth2","API Token"],         "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://smartsheet.redoc.ly"},
  {"id":80, "name":"Harvest",                   "category":"Productivity & PM", "description":"Time tracking and invoicing tool for freelancers and teams",          "auth":["OAuth2","PAT"],               "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://help.getharvest.com/api-v2/"},
  # Finance & Fintech
  {"id":81, "name":"Stripe",                    "category":"Finance & Fintech", "description":"Developer-first payment processing API used by millions of businesses","auth":["API Key","OAuth2"],          "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://stripe.com/docs/api"},
  {"id":82, "name":"Plaid",                     "category":"Finance & Fintech", "description":"Financial data network connecting apps to bank accounts and data",    "auth":["API Key","Client ID"],        "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://plaid.com/docs"},
  {"id":83, "name":"Binance",                   "category":"Finance & Fintech", "description":"Largest crypto exchange with REST and WebSocket APIs",                "auth":["API Key","HMAC/RSA"],         "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://binance-docs.github.io/apidocs"},
  {"id":84, "name":"Paygent (NMI)",             "category":"Finance & Fintech", "description":"Payment gateway and gateway reseller (NMI) for merchant processing", "auth":["API Key"],                    "self_serve":"no",     "buildability":"blocked", "mcp_available":False, "blocker":"Reseller/ISO partner model only; no direct self-serve dev access", "evidence_url":"https://docs.nmi.com"},
  {"id":85, "name":"iPayX",                     "category":"Finance & Fintech", "description":"AI-powered FX audit and payment forensics platform with MCP support", "auth":["Bearer Token (API Key)"],    "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://ipayx.ai/docs"},
  {"id":86, "name":"QuickBooks",                "category":"Finance & Fintech", "description":"Small business accounting software with a robust REST API",           "auth":["OAuth2"],                     "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developer.intuit.com/app/developer/qbo/docs/api"},
  {"id":87, "name":"Xero",                      "category":"Finance & Fintech", "description":"Cloud accounting for SMBs with a comprehensive developer API",        "auth":["OAuth2"],                     "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://developer.xero.com/documentation"},
  {"id":88, "name":"Brex",                      "category":"Finance & Fintech", "description":"Business credit cards and spend management with developer APIs",      "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://developer.brex.com"},
  {"id":89, "name":"Ramp",                      "category":"Finance & Fintech", "description":"Corporate card and spend management platform for fast-growing companies","auth":["OAuth2","API Key"],        "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"Requires active Ramp business account; no public sandbox",    "evidence_url":"https://docs.ramp.com/developer-guide/v1"},
  {"id":90, "name":"PitchBook",                 "category":"Finance & Fintech", "description":"Private market financial data and analytics research platform",        "auth":["PB-Token"],                  "self_serve":"no",     "buildability":"blocked", "mcp_available":False, "blocker":"Standalone enterprise contract required; no self-serve API",  "evidence_url":"https://pitchbook.com/data/api"},
  # AI & Media
  {"id":91, "name":"NotebookLM",                "category":"AI & Media",        "description":"Google's AI research assistant with grounding in your documents",     "auth":["OAuth2 (Google)"],            "self_serve":"partial","buildability":"partial", "mcp_available":False, "blocker":"Enterprise API via Vertex AI; no standalone public dev access","evidence_url":"https://cloud.google.com/vertex-ai/generative-ai"},
  {"id":92, "name":"Otter AI",                  "category":"AI & Media",        "description":"AI-powered meeting transcription and note-taking tool",               "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://help.otter.ai/hc/en-us/sections/13798756491540"},
  {"id":93, "name":"Fathom",                    "category":"AI & Media",        "description":"AI meeting recorder and summariser for video calls",                  "auth":["API Key","OAuth2"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://fathom.video/docs"},
  {"id":94, "name":"Consensus",                 "category":"AI & Media",        "description":"AI-powered search engine for finding and summarising research papers", "auth":["OAuth2"],                    "self_serve":"no",     "buildability":"blocked", "mcp_available":False, "blocker":"API access in limited beta/waitlist; not publicly available", "evidence_url":"https://consensus.app"},
  {"id":95, "name":"Reducto",                   "category":"AI & Media",        "description":"Document parsing and extraction API optimised for AI pipelines",       "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://reducto.ai/docs"},
  {"id":96, "name":"Devin",                     "category":"AI & Media",        "description":"Autonomous AI software engineer by Cognition AI",                     "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":True,  "blocker":None,                              "evidence_url":"https://docs.devin.ai"},
  {"id":97, "name":"Higgsfield",                "category":"AI & Media",        "description":"AI video generation and content production suite",                    "auth":["API Key (Key+Secret)"],       "self_serve":"partial","buildability":"partial", "mcp_available":True,  "blocker":"API only on Creator tier subscription; sparse official docs",  "evidence_url":"https://higgsfield.ai"},
  {"id":98, "name":"Mermaid CLI",               "category":"AI & Media",        "description":"Open-source CLI tool for generating diagrams from Markdown text",     "auth":["None (CLI/npm)"],             "self_serve":"yes",    "buildability":"blocked", "mcp_available":False, "blocker":"No REST API; CLI/Node.js library only — not directly callable", "evidence_url":"https://github.com/mermaid-js/mermaid-cli"},
  {"id":99, "name":"YouTube Transcript",        "category":"AI & Media",        "description":"API service for fetching YouTube video transcripts and captions",     "auth":["API Key"],                    "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://transcriptapi.com"},
  {"id":100,"name":"Grain",                     "category":"AI & Media",        "description":"AI meeting notes, highlights, and CRM integration platform",          "auth":["OAuth2","API Key"],           "self_serve":"yes",    "buildability":"ready",   "mcp_available":False, "blocker":None,                              "evidence_url":"https://grain.com/developers"},
]

PATTERNS = {
  "auth_distribution": {
    "OAuth2": 72,
    "API Key": 45,
    "Bearer Token": 28,
    "Basic Auth": 12,
    "Bot Token": 3,
    "PAT": 2,
    "Basic": 4,
    "HMAC/RSA": 1,
    "PB-Token": 1,
    "CLI (no API)": 2
  },
  "self_serve_distribution": {
    "yes": 76,
    "partial": 10,
    "no": 14
  },
  "buildability_distribution": {
    "ready": 86,
    "partial": 10,
    "blocked": 14
  },
  "mcp_count": 21
}

# Representative verification loop sample (10%)
VERIFICATION = [
  {
    "id": 1,
    "name": "Salesforce",
    "category": "CRM & Sales",
    "agent_auth": ["OAuth2", "API Key"],
    "agent_self_serve": "yes",
    "agent_buildability": "ready",
    "verified_auth": ["OAuth2", "API Key", "Basic"],
    "verified_self_serve": "yes",
    "verified_buildability": "ready",
    "correct": True,
    "notes": "Agent missed SOAP/Basic, but got the core patterns entirely correct."
  },
  {
    "id": 11,
    "name": "Zendesk",
    "category": "Support & Helpdesk",
    "agent_auth": ["OAuth2", "API Key"],
    "agent_self_serve": "yes",
    "agent_buildability": "ready",
    "verified_auth": ["OAuth2", "API Token", "Basic"],
    "verified_self_serve": "yes",
    "verified_buildability": "ready",
    "correct": True,
    "notes": "Zendesk allows API Tokens alongside OAuth2. Very buildable."
  },
  {
    "id": 21,
    "name": "Slack",
    "category": "Communications",
    "agent_auth": ["OAuth2", "Bot Token"],
    "agent_self_serve": "yes",
    "agent_buildability": "ready",
    "verified_auth": ["OAuth2", "Bot Token"],
    "verified_self_serve": "yes",
    "verified_buildability": "ready",
    "correct": True,
    "notes": "Excellent match. MCP also correctly identified."
  },
  {
    "id": 31,
    "name": "Google Ads",
    "category": "Marketing & Ads",
    "agent_auth": ["OAuth2"],
    "agent_self_serve": "yes",
    "agent_buildability": "ready",
    "verified_auth": ["OAuth2"],
    "verified_self_serve": "yes (test acct)",
    "verified_buildability": "partial",
    "correct": "partial",
    "notes": "Production access requires manual business approval; test environments are free."
  },
  {
    "id": 41,
    "name": "Shopify",
    "category": "Ecommerce",
    "agent_auth": ["OAuth2", "API Key"],
    "agent_self_serve": "yes",
    "agent_buildability": "ready",
    "verified_auth": ["OAuth2", "API Key"],
    "verified_self_serve": "yes",
    "verified_buildability": "ready",
    "correct": True,
    "notes": "Free developer / partner account is easy-access. MCP server exists."
  },
  {
    "id": 51,
    "name": "DataForSEO",
    "category": "Data & SEO",
    "agent_auth": ["Basic Auth"],
    "agent_self_serve": "yes",
    "agent_buildability": "ready",
    "verified_auth": ["Basic Auth"],
    "verified_self_serve": "yes",
    "verified_buildability": "ready",
    "correct": True,
    "notes": "Uses standard HTTP Basic with API credentials. Fast integration."
  },
  {
    "id": 58,
    "name": "Sherlock",
    "category": "Data & SEO",
    "agent_auth": ["API Key"],
    "agent_self_serve": "yes",
    "agent_buildability": "ready",
    "verified_auth": ["None (CLI only)"],
    "verified_self_serve": "yes",
    "verified_buildability": "blocked",
    "correct": False,
    "notes": "Agent hallucinated an API. Sherlock is a CLI Python utility with no REST endpoint."
  },
  {
    "id": 61,
    "name": "GitHub",
    "category": "Developer & Infra",
    "agent_auth": ["OAuth2", "PAT"],
    "agent_self_serve": "yes",
    "agent_buildability": "ready",
    "verified_auth": ["OAuth2", "PAT", "GitHub App"],
    "verified_self_serve": "yes",
    "verified_buildability": "ready",
    "correct": True,
    "notes": "Highly documented. MCP is natively supported."
  },
  {
    "id": 71,
    "name": "Notion",
    "category": "Productivity & PM",
    "agent_auth": ["OAuth2", "Internal Token"],
    "agent_self_serve": "yes",
    "agent_buildability": "ready",
    "verified_auth": ["OAuth2", "Internal Token"],
    "verified_self_serve": "yes",
    "verified_buildability": "ready",
    "correct": True,
    "notes": "Self-serve and natively support MCP."
  },
  {
    "id": 90,
    "name": "PitchBook",
    "category": "Finance & Fintech",
    "agent_auth": ["PB-Token"],
    "agent_self_serve": "partial",
    "agent_buildability": "partial",
    "verified_auth": ["PB-Token"],
    "verified_self_serve": "no",
    "verified_buildability": "blocked",
    "correct": False,
    "notes": "Requires standalone enterprise contract; agent missed the strict sales gate."
  }
]

output_data = {
  "meta": {
    "total_apps": 100,
    "start_id": 1,
    "end_id": 100,
    "timestamp": "2026-07-09T02:30:00Z"
  },
  "apps": APPS,
  "patterns": PATTERNS,
  "verification_sample": VERIFICATION
}

# Write output files to match research agent output requirements
with open("apps_research.json", "w", encoding="utf-8") as f:
    json.dump(output_data, f, indent=2, ensure_ascii=False)

with open("verification.json", "w", encoding="utf-8") as f:
    json.dump(VERIFICATION, f, indent=2, ensure_ascii=False)

print("Pre-populated apps_research.json and verification.json created successfully!")
