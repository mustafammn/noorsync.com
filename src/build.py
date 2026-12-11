#!/usr/bin/env python3
"""Builds the NoorSync static site into the repo root.
Run:  python3 src/build.py   (from the repo root)
Edit content in this file, rebuild, commit, push."""
from pathlib import Path
import html, datetime, re, hashlib

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://noorsync.com"
EMAIL = "hello@noorsync.com"
PHONE_DISPLAY = "+1 (650) 370-4040"
PHONE_TEL = "+16503704040"
LINKEDIN = "https://www.linkedin.com/company/noorsync"
YEAR = datetime.date.today().year
def ver(f): return hashlib.md5((ROOT / f).read_bytes()).hexdigest()[:8]
CSS_V, JS_V = ver("assets/style.css"), ver("assets/main.js")

NAV = [("/", "Home"), ("/capabilities", "Capabilities"),
       ("/government-contracting", "Work With Us"), ("/about", "About")]

SERVICES = [
    ("QA Strategy and Test Planning", "Practical test strategies, risk-based test plans, quality standards, traceability, and release-readiness reporting.", "plan"),
    ("Test Automation Engineering", "Scalable UI, API, and regression automation built on reusable architecture and wired into CI/CD.", "auto"),
    ("Functional and Manual Testing", "Exploratory, integration, system, regression, and UAT support with clear defect documentation and coverage reporting.", "manual"),
    ("API and Database Validation", "Validation of services, integrations, data integrity, business rules, and backend workflows.", "api"),
    ("Accessibility Testing", "Evaluation against applicable WCAG and Section 508 requirements, with actionable findings.", "a11y"),
    ("Performance and Reliability Testing", "Response times, stability, scalability, and behavior under expected workloads.", "perf"),
    ("CI/CD Quality Integration", "Automated tests, reporting, and quality gates integrated into delivery pipelines.", "cicd"),
    ("AI and LLM Quality Assurance", "Evaluation of LLM outputs, RAG pipelines, and generative AI features for accuracy, safety, and consistency.", "ai"),
    ("Program and Operations Support", "Schedules, risks, action items, documentation, stakeholder communication, reporting, and contract operations.", "ops"),
]

ICONS = {
    "plan": '<path d="M9 5h10M9 12h10M9 19h10M4 5l1 1 2-2M4 12l1 1 2-2M4 19l1 1 2-2"/>',
    "auto": '<path d="M12 3v3M12 18v3M3 12h3M18 12h3M6 6l2 2M16 16l2 2M6 18l2-2M16 8l2-2"/><circle cx="12" cy="12" r="3"/>',
    "manual": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    "api": '<path d="M8 6l-5 6 5 6M16 6l5 6-5 6M14 4l-4 16"/>',
    "a11y": '<circle cx="12" cy="4.5" r="1.8"/><path d="M5 8l7 1.5L19 8M12 9.5V14m0 0l-3.5 6.5M12 14l3.5 6.5"/>',
    "perf": '<path d="M4 18a8 8 0 1116 0"/><path d="M12 18l4-6"/>',
    "cicd": '<path d="M4 12a8 8 0 0113.7-5.7L20 8.5M20 4v4.5h-4.5M20 12a8 8 0 01-13.7 5.7L4 15.5M4 20v-4.5h4.5"/>',
    "ai": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M10 10h4v4h-4zM9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
    "ops": '<rect x="3" y="5" width="18" height="15" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
}

def icon(name):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

LOGO = ('<svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true">'
        '<circle cx="20" cy="20" r="17" fill="none" stroke="currentColor" stroke-width="3"/>'
        '<path d="M12.5 20.5l5.5 5.5 11-12" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def e(s):
    return html.escape(s, quote=True)

def ul(items, cls="checks"):
    return f'<ul class="{cls}">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def cta_band(title="Ready to Discuss Your Requirement?",
             text="Contact NoorSync about a quality-engineering project, RFP, RFQ, subcontracting opportunity, or teaming requirement."):
    return f'''
<section class="section">
  <div class="wrap">
    <div class="cta-band">
      <div>
        <h2>{e(title)}</h2>
        <p>{e(text)}</p>
      </div>
      <div class="btn-row">
        <a class="btn btn-primary" href="/contact">Discuss an Opportunity</a>
        <a class="btn btn-ghost" href="/government-contracting">Ways to Work With Us</a>
      </div>
    </div>
  </div>
</section>'''

def page(path, title, desc, body, active=None):
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{e(t)}</a>' for h, t in NAV)
    canonical = SITE + ("" if path == "/" else path)
    caps = "".join(f'<li><a href="/capabilities">{e(s[0])}</a></li>' for s in SERVICES)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta name="theme-color" content="#0a1220">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={CSS_V}">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"ProfessionalService","name":"NoorSync LLC","url":"{SITE}","email":"{EMAIL}","telephone":"{PHONE_TEL}","areaServed":"US","address":{{"@type":"PostalAddress","addressLocality":"Sacramento","addressRegion":"CA","addressCountry":"US"}},"sameAs":["{LINKEDIN}"],"description":"Software quality engineering, test automation, AI and LLM quality assurance, and program support."}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="NoorSync home">{LOGO}<span>Noor<b>Sync</b></span></a>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span><span></span><span></span></button>
    <nav id="nav" class="nav" aria-label="Main">{nav}<a class="btn btn-primary btn-sm" href="/contact"{" aria-current=\"page\"" if active == "/contact" else ""}>Contact</a></nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <a class="brand" href="/">{LOGO}<span>Noor<b>Sync</b></span></a>
      <p class="muted">Quality engineering and program support for public- and private-sector technology teams.</p>
      <ul class="contact-list">
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li>Sacramento, California · Remote nationwide</li>
        <li><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></li>
      </ul>
    </div>
    <div><h3>Capabilities</h3><ul>{caps}</ul></div>
    <div><h3>Engagement models</h3><ul><li>Fixed-scope consulting</li><li>Ongoing QA support</li><li>Fractional QA leadership</li><li>Staff augmentation</li><li>Subcontracting</li><li>Prime-contractor teaming</li></ul></div>
    <div><h3>Company</h3><ul><li><a href="/">Home</a></li><li><a href="/capabilities">Capabilities</a></li><li><a href="/government-contracting">Contracting</a></li><li><a href="/about">About</a></li><li><a href="/contact">Contact</a></li></ul></div>
  </div>
  <div class="wrap footer-bottom">
    <p>© {YEAR} NoorSync LLC. California Limited Liability Company.</p>
    <p><a href="/privacy">Privacy</a><a href="/terms">Terms</a><a href="/accessibility">Accessibility</a></p>
  </div>
</footer>
<script src="/assets/main.js?v={JS_V}" defer></script>
</body>
</html>
'''

# ---------------------------------------------------------------- HOME
home_services = "".join(
    f'<article class="card reveal">{icon(k)}<h3>{e(t)}</h3><p>{e(d)}</p></article>' for t, d, k in SERVICES)

HOME = f'''
<section class="hero">
  <div class="wrap hero-inner">
    <p class="eyebrow">Quality Engineering · AI Assurance · Delivery Support</p>
    <h1>Reliable software. <span class="grad">Trustworthy AI.</span></h1>
    <p class="lead">NoorSync helps companies and public agencies ship software and AI systems that work, through test automation, AI evaluation, and senior delivery support. Any industry, any size of team.</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="/contact">Discuss an Opportunity</a>
      <a class="btn btn-ghost" href="/capabilities">Explore Capabilities</a>
    </div>
    <ul class="hero-stats" aria-label="Highlights">
      <li><strong>Senior-led</strong><span>Every engagement</span></li>
      <li><strong>Remote</strong><span>Nationwide</span></li>
      <li><strong>LLM · RAG</strong><span>AI quality evaluation</span></li>
      <li><strong>Any industry</strong><span>Commercial and public sector</span></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">What we do</p>
      <h2>Core service areas</h2>
      <p class="muted">Practical quality-engineering and program-support services, delivered directly by company leadership.</p>
    </div>
    <div class="grid-3">{home_services}</div>
    <p class="center"><a class="link-arrow" href="/capabilities">View full capabilities</a></p>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    <div class="reveal">
      <p class="eyebrow">AI quality practice</p>
      <h2>Quality engineering for AI-powered systems</h2>
      <p class="muted">As AI moves into production, quality engineering has to keep pace. NoorSync applies structured evaluation to LLM outputs, RAG pipelines, agentic workflows, and generative AI features so they stay accurate, safe, and aligned with intended behavior.</p>
      <a class="btn btn-ghost" href="/capabilities#ai-quality">See AI capabilities</a>
    </div>
    <div class="panel reveal">
      {ul(["LLM output evaluation and hallucination detection", "RAG pipeline validation and retrieval accuracy testing", "Prompt injection and adversarial safety testing", "Model regression and behavioral drift detection", "Responsible AI documentation and fairness assessment"])}
      <div class="chips"><span>DeepEval</span><span>RAGAS</span><span>TruLens</span><span>Giskard</span><span>PromptFoo</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <p class="eyebrow">Why NoorSync</p>
      <h2>Senior-led delivery. Direct attention on every engagement.</h2>
      <p class="muted">You work directly with senior QA professionals. The people who scope your engagement are the people who deliver it, combining hands-on quality engineering with organized program coordination and clear communication.</p>
      <a class="link-arrow" href="/about">Learn about our approach</a>
    </div>
    <div class="feature-grid reveal">
      <div><h3>Senior-led delivery</h3><p>Direct access to senior personnel.</p></div>
      <div><h3>Flexible scopes</h3><p>From focused assessments to ongoing support.</p></div>
      <div><h3>Technical + operational</h3><p>Testing and program coordination in one partner.</p></div>
      <div><h3>Risk-based</h3><p>Effort goes where failures would cost the most.</p></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Engagement models</p>
      <h2>Ways to work with us</h2>
      <p class="muted">From focused consulting to subcontracting and teaming on larger opportunities.</p>
    </div>
    <div class="pill-grid">
      {"".join(f"<span>{e(x)}</span>" for x in ["Focused QA consulting", "Automation assessments and framework development", "QA staff augmentation", "AI and LLM quality evaluation", "Subcontracting under prime contractors", "Accessibility and regression testing", "Program coordination and documentation", "Small RFQ and task order support", "Teaming for larger opportunities"])}
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Industries</p>
      <h2>Experience across industries</h2>
      <p class="muted">Our quality practices carry across domains. Key personnel have delivered in regulated, high-stakes environments.</p>
    </div>
    <div class="pill-grid">{"".join(f"<span>{e(x)}</span>" for x in ["Healthcare and insurance", "Financial services and fintech", "SaaS and technology", "Government and public sector", "Utilities and energy", "E-commerce and retail", "AI and machine learning products", "Public safety"])}</div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="gov-card reveal">
      <div>
        <p class="eyebrow">Commercial or government</p>
        <h2>Direct engagements, subcontracts, or teaming</h2>
        <p class="muted">Work with NoorSync directly on a project or retainer, or bring us in as a subcontractor or teaming partner. We are registered in SAM.gov for government opportunities.</p>
      </div>
      <a class="btn btn-primary" href="/government-contracting">Ways to Work With Us</a>
    </div>
  </div>
</section>
{cta_band("Discuss your quality engineering or program-support needs", "Contact NoorSync about an upcoming project, RFP, RFQ, subcontracting opportunity, or teaming requirement.")}
'''

# ---------------------------------------------------------------- CAPABILITIES
TOOLKIT = [
    ("Languages", "Java, Python, JavaScript, TypeScript, SQL, Groovy, Bash / Shell"),
    ("UI automation", "Selenium WebDriver, Playwright, Cypress, WebdriverIO, Appium, Puppeteer, Robot Framework"),
    ("Test frameworks", "TestNG, JUnit, pytest, unittest, Cucumber / Gherkin, SpecFlow, Mocha, Jest, Vitest"),
    ("API and service testing", "Rest Assured, Postman, Newman, Insomnia, SoapUI, Karate DSL, Pact, requests, httpx"),
    ("Performance and load", "Apache JMeter, Gatling, k6, Locust, Artillery, BlazeMeter"),
    ("Security and DAST", "OWASP ZAP, Burp Suite (community), Nikto, Snyk, Trivy, OWASP Top 10 validation"),
    ("Accessibility", "axe-core, axe DevTools, WAVE, Lighthouse, NVDA, VoiceOver, Pa11y, Deque WorldSpace"),
    ("AI-assisted testing", "Testim, Mabl, Applitools Eyes, Functionize, Healenium, Diffblue Cover, GitHub Copilot, ChatGPT / Claude for test ideation"),
    ("AI and LLM quality", "DeepEval, RAGAS, TruLens, Giskard, PromptFoo, LangSmith / LangFuse, OpenAI Evals, Weights & Biases"),
    ("Data and database", "SQL (PostgreSQL, MySQL, Oracle, MSSQL), dbt tests, Great Expectations, Pandas profiling, ETL validation, data contract testing, schema drift detection"),
    ("Cloud and infrastructure", "AWS (S3, Lambda, RDS, ECS), Azure DevOps, Docker, Kubernetes, Terraform, LocalStack"),
    ("CI/CD and DevOps", "Jenkins, GitHub Actions, GitLab CI, CircleCI, Azure Pipelines, ArgoCD, SonarQube, Allure, ReportPortal"),
    ("Enterprise and low-code", "Tricentis Tosca, Micro Focus UFT / ALM, Katalon Studio, TestRail, Zephyr, Xray (Jira)"),
    ("Observability", "Grafana, Prometheus, Datadog, New Relic, Splunk, ELK Stack, OpenTelemetry"),
    ("Collaboration", "Git, GitHub, GitLab, Bitbucket, Jira, Confluence, Slack integrations"),
]
AI_GROUPS = [
    ("LLM Output Evaluation", ["Factuality and hallucination detection", "Toxicity and safety screening", "Coherence and relevance scoring", "Instruction-following compliance", "Latency and throughput benchmarking"]),
    ("RAG Pipeline Validation", ["Retrieval accuracy and recall testing", "Embedding quality assessment", "Context window utilization analysis", "Answer grounding verification", "Knowledge base drift detection"]),
    ("Adversarial and Safety Testing", ["Prompt injection and jailbreak testing", "Data leakage and PII exposure checks", "Adversarial input robustness", "Guardrail effectiveness validation", "Red-teaming for generative AI"]),
    ("Model Regression and Drift", ["Baseline behavioral benchmarking", "Model version regression suites", "Output distribution drift detection", "Fine-tune quality validation", "A/B evaluation of model variants"]),
    ("Fairness and Responsible AI", ["Bias and fairness assessment", "Demographic parity analysis", "Responsible AI checklist validation", "Explainability and transparency review", "Regulatory alignment documentation"]),
]
toolkit_html = "".join(f'<div class="tk-row"><h3>{e(k)}</h3><p>{"".join(f"<span>{e(x.strip())}</span>" for x in re.split(r", (?![^()]*\))", v))}</p></div>' for k, v in TOOLKIT)
ai_html = "".join(f'<article class="card">{"<h3>"+e(t)+"</h3>"}{ul(items)}</article>' for t, items in AI_GROUPS)

CAPS = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Capabilities</p>
    <h1>Software quality engineering and program support</h1>
    <p class="lead">From traditional QA to AI-assisted testing, LLM evaluation, RAG pipeline validation, and data quality: one partner for quality across the full technology stack.</p>
    <nav class="toc" aria-label="On this page">
      <a href="#qa">QA Engineering</a><a href="#automation">Test Automation</a><a href="#toolkit">Technical Toolkit</a><a href="#ai-quality">AI &amp; LLM Quality</a><a href="#a11y-perf">Accessibility &amp; Performance</a><a href="#program">Program Support</a><a href="#deliverables">Deliverables</a>
    </nav>
  </div>
</section>

<section class="section" id="qa">
  <div class="wrap split">
    <div><p class="eyebrow">Quality practice</p><h2>Software Quality Engineering</h2><p class="muted">Risk-based planning, disciplined execution, and reporting that tells stakeholders whether a release is ready.</p></div>
    <div class="panel">{ul(["QA strategy and test planning", "Risk-based testing", "Requirements analysis and traceability", "Functional, integration, system, and regression testing", "Exploratory and user acceptance testing support", "Defect lifecycle management", "Release readiness assessments", "Test reporting and quality metrics", "AI-augmented test planning and coverage analysis", "Quality strategy for AI-powered and LLM-based systems", "Prompt quality review and acceptance criteria definition", "AI model output validation and behavioral testing"], "checks cols-2")}</div>
  </div>
</section>

<section class="section alt" id="automation">
  <div class="wrap split">
    <div><p class="eyebrow">Automation practice</p><h2>Test Automation</h2><p class="muted">Maintainable frameworks that run in your pipeline and produce evidence your team trusts.</p></div>
    <div class="panel">{ul(["Automation strategy and feasibility assessments", "Page Object Model and reusable framework architecture", "Data-driven, hybrid, BDD, and TDD approaches where appropriate", "UI and API automation", "Regression suite development", "Cross-browser and cross-device testing", "Test data management", "Parallel and scheduled execution", "CI/CD pipeline integration", "Failure evidence, logging, screenshots, and reporting", "AI-assisted test generation and self-healing selectors", "LLM-driven test case synthesis from requirements", "Automated regression for AI model outputs and embeddings", "Continuous evaluation pipelines for generative AI"], "checks cols-2")}</div>
  </div>
</section>

<section class="section" id="toolkit">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Tools and technologies</p><h2>Technical Toolkit</h2><p class="muted">We work with the tools your team already uses.</p></div>
    <div class="toolkit">{toolkit_html}</div>
  </div>
</section>

<section class="section alt" id="ai-quality">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">AI quality practice</p><h2>AI and LLM Quality Assurance</h2><p class="muted">As AI systems move into production, quality engineering has to evolve beyond traditional testing. NoorSync applies structured evaluation to LLM outputs, RAG pipelines, agentic workflows, and generative AI features so they are accurate, safe, reliable, and aligned with intended behavior.</p></div>
    <div class="grid-3">{ai_html}</div>
  </div>
</section>

<section class="section" id="a11y-perf">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Beyond functional testing</p><h2>Accessibility, Performance, and AI System Validation</h2></div>
    <div class="grid-3">
      <article class="card">{icon("a11y")}<h3>Accessibility</h3><p>Testing aligned with WCAG and Section 508 expectations, using automated scanners and screen readers.</p></article>
      <article class="card">{icon("perf")}<h3>Performance</h3><p>Load, reliability, and throughput testing against realistic workloads.</p></article>
      <article class="card">{icon("ai")}<h3>AI System Validation</h3><p>Quality, safety, and fairness checks for LLM outputs, RAG pipelines, recommendation engines, and generative features.</p></article>
    </div>
  </div>
</section>

<section class="section alt" id="program">
  <div class="wrap split">
    <div><p class="eyebrow">Delivery support</p><h2>Program, Project, and Operations Support</h2><p class="muted">Organized coordination that keeps schedules, risks, and stakeholders aligned.</p></div>
    <div class="panel">{ul(["Schedule and milestone coordination", "Risk, issue, dependency, and action item tracking", "Meeting coordination and follow-up", "Status reports and executive summaries", "Stakeholder communications", "Documentation management", "Resource and subcontractor coordination", "Operational process development", "Contract administration support", "AI project quality governance and evaluation planning", "Responsible AI checklist coordination", "AI risk and compliance tracking"], "checks cols-2")}</div>
  </div>
</section>

<section class="section" id="deliverables">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Engagement outputs</p><h2>Deliverables</h2></div>
    <div class="pill-grid">{"".join(f"<span>{e(x)}</span>" for x in ["Test strategies and test plans", "Requirements traceability matrices", "Manual and automated test cases", "Automation frameworks and scripts", "Defect reports", "Test execution reports", "Accessibility findings", "Performance test findings", "Release readiness summaries", "Risk and action item registers", "Project status reports", "Technical and process documentation", "LLM and AI evaluation reports", "RAG pipeline quality assessments", "AI behavioral test suites", "Responsible AI documentation"])}</div>
  </div>
</section>
{cta_band("Discuss your requirement", "Contact NoorSync about a quality engineering project, automation initiative, RFP, RFQ, staff augmentation need, subcontracting role, or teaming opportunity.")}
'''

# ---------------------------------------------------------------- CONTRACTING
COMMERCIAL = [("Project-based contract", "Fixed-scope delivery for a defined release, product launch, or quality initiative. NoorSync owns the QA workstream end to end."),
              ("Staff augmentation", "Senior QA engineers embedded in your team, working alongside your developers, PMs, and DevOps."),
              ("Retainer and ongoing support", "Continuous quality coverage across sprints, releases, and regression cycles, scaled to your cadence."),
              ("Assessment and advisory", "One-time QA maturity assessment, automation audit, or AI quality evaluation with a written findings report.")]
GOV = [("Subcontracting", "Available as a subcontractor under established prime contractors on government technology programs."),
       ("Teaming", "Open to teaming with prime contractors seeking focused QA, test automation, or program support capability."),
       ("Task order support", "Available for small RFQ and task order work in quality engineering, accessibility testing, or program coordination."),
       ("Staff augmentation", "Senior QA and program support personnel to augment government program teams.")]
FACTS = [("Company name", "NoorSync LLC"), ("Entity type", "California Limited Liability Company"),
         ("Headquarters", "Sacramento, California"), ("Service area", "California and remote nationwide"),
         ("Email", EMAIL), ("Phone", PHONE_DISPLAY), ("Website", "noorsync.com")]

def cards(rows):
    return "".join(f'<article class="card"><h3>{e(t)}</h3><p>{e(d)}</p></article>' for t, d in rows)

CONTRACT = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Work with us</p>
    <h1>Flexible ways to work together</h1>
    <p class="lead">NoorSync LLC is an emerging California small business providing quality engineering, test automation, AI quality evaluation, program coordination, and operational support to government agencies and private-sector organizations.</p>
    <nav class="toc" aria-label="On this page"><a href="#commercial">Commercial</a><a href="#government">Government</a><a href="#company">Company information</a></nav>
  </div>
</section>
<section class="section" id="commercial">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Commercial contracts</p><h2>Senior-led QA on a contract basis</h2><p class="muted">For technology companies, product teams, and consulting organizations. Engagements are scoped to fit your delivery model.</p></div>
    <div class="grid-4">{cards(COMMERCIAL)}</div>
    <h3 class="sub">Industries served</h3>
    <div class="pill-grid">{"".join(f"<span>{e(x)}</span>" for x in ["SaaS and cloud platforms", "Financial technology", "Healthcare and life sciences", "Government technology contractors", "AI and machine learning products", "E-commerce and consumer applications"])}</div>
    <p><a class="btn btn-ghost" href="/contact?type=commercial">Discuss a commercial engagement</a></p>
  </div>
</section>
<section class="section alt" id="government">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Government contracting</p><h2>Support for agencies and prime contractors</h2><p class="muted">Available to support federal, state, and local government agencies and prime contractors with senior-led quality engineering and program support.</p></div>
    <div class="grid-4">{cards(GOV)}</div>
    <h3 class="sub">Core capabilities</h3>
    <div class="panel">{ul(["Software quality assurance and independent testing", "Test automation framework development", "UI, API, database, and regression testing", "Accessibility and Section 508 testing", "CI/CD quality integration", "QA documentation and release readiness reporting", "AI and LLM quality assurance and evaluation", "RAG pipeline validation and prompt safety testing", "Program and project coordination", "Stakeholder communications and operational support"], "checks cols-2")}</div>
    <p><a class="btn btn-ghost" href="/contact?type=government">Contact us about government work</a></p>
  </div>
</section>
<section class="section" id="company">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Company information</p><h2>At a glance</h2>
      <dl class="facts">{"".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in FACTS)}</dl>
    </div>
    <div class="panel capability">
      <p class="eyebrow">Capability statement</p>
      <h3>Request NoorSync LLC's capability statement</h3>
      <p class="muted">Contact us for current company information and to discuss how our capabilities align with your requirement.</p>
      <a class="btn btn-primary" href="/contact?type=capability">Request Capability Statement</a>
    </div>
  </div>
</section>
{cta_band("Ready to discuss an opportunity?", "Contact NoorSync LLC about an RFP, RFQ, subcontracting opportunity, or teaming requirement.")}
'''

# ---------------------------------------------------------------- ABOUT
VALUES = [("Integrity", "We describe our qualifications and capacity accurately."), ("Quality", "We use disciplined, risk-based testing practices."),
          ("Accountability", "We communicate clearly and take ownership of deliverables."), ("Accessibility", "We support digital experiences that serve diverse users."),
          ("Continuous Improvement", "We refine tools, processes, and skills as technology evolves."), ("Partnership", "We work collaboratively with clients, prime contractors, and delivery teams.")]
STEPS = [("Understand the requirement", "Review business goals, technical scope, risks, delivery constraints, and acceptance criteria."),
         ("Establish the quality approach", "Define coverage, responsibilities, tools, environments, traceability, reporting, and quality gates."),
         ("Execute and communicate", "Perform the agreed testing or program support while documenting progress, issues, risks, and results."),
         ("Deliver actionable evidence", "Provide test results, defects, recommendations, documentation, and release-readiness information."),
         ("Improve and transition", "Refine repeatable processes and hand documentation and knowledge to the client team.")]

def steps(rows):
    return '<ol class="steps">' + "".join(f'<li><span class="num">{i:02d}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(rows, 1)) + "</ol>"

ABOUT = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">About NoorSync</p>
    <h1>Founder-led quality engineering, delivered with detailed attention</h1>
    <p class="lead">NoorSync LLC is a California technology-services company built on one principle: every engagement gets direct senior attention, disciplined quality practices, and clear, accountable communication from start to finish.</p>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div><p class="eyebrow">Who we are</p><h2>An intentionally focused delivery model</h2>
      <p class="muted">We help organizations improve software reliability, strengthen testing practices, and bring structure and visibility to technology delivery. Clients get direct attention from company leadership, practical recommendations, and services sized to the actual scope.</p>
      <p class="muted">NoorSync is available for focused consulting, staff augmentation, subcontracting under established prime contractors, and teaming on larger opportunities.</p></div>
    <div class="stack">
      <div class="panel"><p class="eyebrow">Our mission</p><p>Help organizations deliver dependable, accessible, and well-tested digital systems through disciplined quality engineering, clear communication, and accountable execution.</p></div>
      <div class="panel"><p class="eyebrow">Our vision</p><p>Become a trusted quality-engineering and program-support partner for public- and private-sector organizations, building a record of excellent performance one engagement at a time.</p></div>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">What we stand for</p><h2>Our values</h2></div>
    <div class="grid-3">{cards(VALUES)}</div>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div><p class="eyebrow">Our team</p><h2>Senior QA professionals. Every engagement.</h2>
      <p class="muted">Our team brings enterprise software quality engineering experience across healthcare, financial technology, utilities, and consulting, designing and executing test strategies for high-stakes systems where reliability and compliance matter.</p>
      <p class="muted">The people who scope your engagement are the people who deliver it. No handoffs to junior staff and no diluted attention.</p></div>
    <div class="panel"><p class="eyebrow">Representative experience of key personnel</p>
      {ul(["Enterprise QA automation and regression testing", "Healthcare, utilities, financial technology, and consulting environments", "UI, API, database, cloud, streaming, accessibility, and CI/CD testing", "Automation framework development and maintenance", "AI and LLM quality evaluation, RAG validation, and responsible AI documentation", "Cross-functional Agile collaboration", "Program coordination, stakeholder communications, and operations"])}
      <p class="fine">This experience was performed by NoorSync's key personnel while employed by other organizations. It shows the qualifications of proposed key personnel and does not represent corporate past performance of NoorSync.</p>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">How we work</p><h2>A practical, transparent delivery approach</h2></div>
    {steps(STEPS)}
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="panel">
      <p class="eyebrow">Our commitments</p><h2>Quality, security, and accessibility</h2>
      <p class="muted">NoorSync is committed to responsible handling of client information, role-appropriate access, clear documentation, and compliance with contract-specific security requirements. Security practices are defined by the scope, client environment, and contractual obligations.</p>
      <p class="muted">When in scope, we test against applicable accessibility and security requirements, including WCAG, Section 508, OWASP-informed practices, and client-defined controls.</p>
    </div>
  </div>
</section>
{cta_band()}
'''

# ---------------------------------------------------------------- CONTACT
OPP = [("commercial", "Commercial project"), ("government", "Government opportunity"), ("teaming", "Prime contractor teaming"),
       ("subcontracting", "Subcontracting"), ("staffaug", "Staff augmentation"), ("capability", "Capability statement request"), ("general", "General inquiry")]
FAQ = [("What types of engagements does NoorSync support?", "Fixed-scope projects, ongoing QA support, fractional QA leadership, staff augmentation, assessments, subcontracting, and prime-contractor teaming."),
       ("Is NoorSync available for government contracting?", "Yes. NoorSync supports federal, state, and local agencies and prime contractors through subcontracting, teaming, task order support, and staff augmentation."),
       ("How quickly can NoorSync begin an engagement?", "We confirm every inquiry within one business day and can usually start soon after scope and terms are agreed. Ask about your specific timeline."),
       ("Does NoorSync work remotely?", "Yes. NoorSync is based in Sacramento, California and supports clients remotely nationwide."),
       ("How do I request a capability statement?", "Choose “Capability statement request” in the form or email hello@noorsync.com.")]
svc_checks = "".join(f'<label class="check"><input type="checkbox" name="services" value="{e(s[0])}"><span>{e(s[0])}</span></label>' for s in SERVICES + [("RAG Pipeline Validation", "", "")])

CONTACT = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Contact</p>
    <h1>Let's discuss your requirement</h1>
    <p class="lead">Reach out about a quality-engineering project, automation initiative, RFP, RFQ, staff-augmentation need, subcontracting role, or teaming opportunity.</p>
  </div>
</section>
<section class="section">
  <div class="wrap contact-grid">
    <form class="panel form" id="inquiry" novalidate>
      <h2>Send an inquiry</h2>
      <p class="fine">Fields marked * are required. Your information is used only to respond to your inquiry.</p>
      <div class="row-2">
        <label>Full name *<input name="name" autocomplete="name" required></label>
        <label>Organization *<input name="org" autocomplete="organization" required></label>
      </div>
      <div class="row-2">
        <label>Work email *<input type="email" name="email" autocomplete="email" required></label>
        <label>Phone<input type="tel" name="phone" autocomplete="tel"></label>
      </div>
      <div class="row-2">
        <label>Opportunity type *<select name="type" required><option value="">Select…</option>{"".join(f'<option value="{k}">{e(v)}</option>' for k, v in OPP)}</select></label>
        <label>Response due date<input type="date" name="due"></label>
      </div>
      <label>Project or solicitation name<input name="project"></label>
      <fieldset><legend>Services needed</legend><div class="check-grid">{svc_checks}</div></fieldset>
      <label>Message *<textarea name="message" rows="5" required></textarea></label>
      <label class="check"><input type="checkbox" name="consent" required><span>I consent to NoorSync using this information to respond to my inquiry. See the <a href="/privacy">Privacy Policy</a>.</span></label>
      <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn btn-primary" type="submit">Send Inquiry</button>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>
    <aside class="stack">
      <div class="panel">
        <p class="eyebrow">Direct contact</p>
        <h3>NoorSync LLC</h3>
        <ul class="contact-list">
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
          <li>Sacramento, California · Remote nationwide</li>
          <li><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></li>
        </ul>
      </div>
      <div class="panel">
        <p class="eyebrow">What happens next</p>
        {steps([("Submit your inquiry", "Your details, opportunity type, and a short description."), ("Initial review", "We confirm receipt within one business day."), ("Discovery call", "A brief call on scope, timeline, and requirements."), ("Proposal or next steps", "A written response, capability statement, or proposal.")])}
      </div>
    </aside>
  </div>
</section>
<section class="section alt">
  <div class="wrap narrow">
    <div class="section-head"><p class="eyebrow">FAQ</p><h2>Frequently asked questions</h2></div>
    {"".join(f"<details class='faq'><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ)}
  </div>
</section>
'''

# ---------------------------------------------------------------- LEGAL
def legal(title, paras):
    return f'''<section class="page-hero"><div class="wrap narrow"><p class="eyebrow">Legal</p><h1>{e(title)}</h1><p class="fine">Last updated {datetime.date.today():%B %Y}</p></div></section>
<section class="section"><div class="wrap narrow prose">{"".join(f"<h2>{e(h)}</h2><p>{p}</p>" for h, p in paras)}</div></section>'''

PRIVACY = legal("Privacy Policy", [
    ("Information we collect", "When you send an inquiry, we receive the details you enter, such as your name, organization, email, phone, and message. This site does not use advertising or tracking cookies."),
    ("Form delivery", "Contact form submissions are delivered to our inbox by FormSubmit (formsubmit.co), an email relay service, which processes them only to deliver them."),
    ("How we use it", "We use your information only to respond to your inquiry and discuss a potential engagement. We do not sell or share it with third parties for marketing."),
    ("Hosting", "This site is hosted on GitHub Pages, which may log basic technical data such as IP addresses for security and reliability. See GitHub's privacy statement for details."),
    ("Your choices", f"To ask what we hold about you or to have it deleted, email <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."),
])
TERMS = legal("Terms of Use", [
    ("Use of this site", "This site provides general information about NoorSync LLC and its services. Content may change without notice and is not an offer or contract."),
    ("No warranty", "The site is provided as is, without warranties of any kind. Engagement terms are set only in a signed agreement."),
    ("Intellectual property", "Site content and the NoorSync name and logo belong to NoorSync LLC. Third-party tool names are trademarks of their owners and are listed only to describe experience."),
    ("Governing law", "These terms are governed by the laws of the State of California."),
])
A11Y = legal("Accessibility Statement", [
    ("Our commitment", "NoorSync aims for this site to conform to WCAG 2.2 Level AA. It uses semantic HTML, keyboard-accessible navigation, visible focus states, sufficient color contrast, and respects reduced-motion settings."),
    ("Feedback", f"If you run into a barrier, email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> and we will respond within two business days."),
])
NOTFOUND = '''<section class="page-hero"><div class="wrap narrow center"><p class="eyebrow">404</p><h1>Page not found</h1><p class="lead">The page you are looking for doesn't exist or has moved.</p><div class="btn-row center"><a class="btn btn-primary" href="/">Go home</a><a class="btn btn-ghost" href="/contact">Contact us</a></div></div></section>'''

PAGES = [
    ("index.html", "/", "NoorSync | Software Quality Engineering and AI Assurance", "NoorSync LLC helps companies and public agencies ship reliable software and trustworthy AI through test automation, AI evaluation, and delivery support.", HOME, "/"),
    ("capabilities.html", "/capabilities", "Capabilities | NoorSync", "QA engineering, test automation, technical toolkit, AI and LLM quality assurance, accessibility, performance, and program support from NoorSync LLC.", CAPS, "/capabilities"),
    ("government-contracting.html", "/government-contracting", "Work With Us | NoorSync", "Project, retainer, staff augmentation, subcontracting, and teaming engagements with NoorSync LLC for commercial and government teams.", CONTRACT, "/government-contracting"),
    ("about.html", "/about", "About | NoorSync", "Founder-led, senior-delivered quality engineering. NoorSync's mission, values, team, and delivery approach.", ABOUT, "/about"),
    ("contact.html", "/contact", "Contact | NoorSync", "Contact NoorSync LLC about a QA project, RFP, RFQ, subcontracting, staff augmentation, or teaming opportunity.", CONTACT, "/contact"),
    ("privacy.html", "/privacy", "Privacy Policy | NoorSync", "NoorSync LLC privacy policy.", PRIVACY, None),
    ("terms.html", "/terms", "Terms of Use | NoorSync", "NoorSync LLC terms of use.", TERMS, None),
    ("accessibility.html", "/accessibility", "Accessibility | NoorSync", "NoorSync LLC accessibility statement.", A11Y, None),
    ("404.html", "/404", "Page not found | NoorSync", "Page not found.", NOTFOUND, None),
]

for fn, path, title, desc, body, active in PAGES:
    (ROOT / fn).write_text(page(path, title, desc, body, active), encoding="utf-8")

(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}{'' if p == '/' else p}</loc></url>\n" for _, p, *_ in PAGES if p != "/404") + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(ROOT / "CNAME").write_text("noorsync.com\n")
print("built", len(PAGES), "pages")
