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

NAV = [("/", "Home"), ("/capabilities", "Services"),
       ("/packages", "Packages"), ("/government-contracting", "Work With Us"), ("/about", "About")]

PILLARS = [
    ("ai-solutions", "AI Solutions", "spark",
     "Put AI to work safely. We design, build, and evaluate AI assistants, automations, and data-driven features that your team and customers can rely on.",
     ["AI readiness and use-case strategy", "Custom AI assistants and RAG knowledge search", "Workflow automation and AI agents", "LLM evaluation, red-teaming, and guardrails", "AI governance and responsible-AI documentation"]),
    ("software-engineering", "Software Engineering", "code",
     "Modern web applications, APIs, and integrations, built to be maintainable, accessible, and ready to scale in the cloud.",
     ["Web application development", "Legacy modernization", "APIs and system integrations", "Cloud and DevOps pipelines", "Data platforms and dashboards"]),
    ("assurance", "Quality and Security Assurance", "shield",
     "Independent verification that your software works, performs, is accessible, and holds up under attack, before your users find out the hard way.",
     ["Test strategy and automation", "Functional, API, and data testing", "Performance and reliability testing", "Accessibility and compliance testing", "Security and vulnerability testing"]),
    ("talent", "IT Talent and Delivery", "team",
     "Senior specialists embedded in your team, and delivery leadership that keeps projects on schedule, on budget, and visible.",
     ["IT staff augmentation", "Fractional engineering and QA leadership", "Project and program management", "Agile delivery coaching", "Subcontracting and teaming"]),
]
SERVICES = [(p[1], p[3], p[2]) for p in PILLARS]
SERVICE_OPTIONS = ["AI strategy and solutions", "AI evaluation and governance", "Web or software development", "Modernization and integrations",
                   "Cloud and DevOps", "Test automation and QA", "Accessibility testing", "Security testing", "Staff augmentation", "Project or program management"]

ICONS = {
    "plan": '<path d="M9 5h10M9 12h10M9 19h10M4 5l1 1 2-2M4 12l1 1 2-2M4 19l1 1 2-2"/>',
    "auto": '<path d="M12 3v3M12 18v3M3 12h3M18 12h3M6 6l2 2M16 16l2 2M6 18l2-2M16 8l2-2"/><circle cx="12" cy="12" r="3"/>',
    "manual": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
    "api": '<path d="M8 6l-5 6 5 6M16 6l5 6-5 6M14 4l-4 16"/>',
    "a11y": '<circle cx="12" cy="4.5" r="1.8"/><path d="M5 8l7 1.5L19 8M12 9.5V14m0 0l-3.5 6.5M12 14l3.5 6.5"/>',
    "perf": '<path d="M4 18a8 8 0 1116 0"/><path d="M12 18l4-6"/>',
    "cicd": '<path d="M4 12a8 8 0 0113.7-5.7L20 8.5M20 4v4.5h-4.5M20 12a8 8 0 01-13.7 5.7L4 15.5M4 20v-4.5h4.5"/>',
    "ai": '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M10 10h4v4h-4zM9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
    "spark": '<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/><path d="M13.5 4l-3 16"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.3 8.2-8 9-4.7-.8-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "team": '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9.5" r="2.3"/><path d="M3.5 20c.6-3.4 2.8-5.5 5.5-5.5s4.9 2.1 5.5 5.5M15 14.6c2.6-.3 4.8 1.5 5.5 5.4"/>',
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
             text="Tell us about your AI, software, or assurance project, or a subcontracting or teaming opportunity."):
    return f'''
<section class="section">
  <div class="wrap">
    <div class="cta-band">
      <div>
        <h2>{e(title)}</h2>
        <p>{e(text)}</p>
      </div>
      <div class="btn-row">
        <a class="btn btn-primary" href="/contact">Start a Project</a>
        <a class="btn btn-ghost" href="/government-contracting">Ways to Work With Us</a>
      </div>
    </div>
  </div>
</section>'''

def page(path, title, desc, body, active=None):
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{e(t)}</a>' for h, t in NAV)
    canonical = SITE + ("" if path == "/" else path)
    caps = "".join(f'<li><a href="/capabilities#{p[0]}">{e(p[1])}</a></li>' for p in PILLARS)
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
<meta name="theme-color" content="#070b18">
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
      <p class="muted">AI, software engineering, and assurance for organizations that need technology they can trust.</p>
      <ul class="contact-list">
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
        <li>Serving clients worldwide</li>
        <li><a href="{LINKEDIN}" rel="noopener">LinkedIn</a></li>
      </ul>
    </div>
    <div><h3>Services</h3><ul>{caps}</ul></div>
    <div><h3>Engagement models</h3><ul><li>Fixed-scope projects</li><li>Ongoing retainers</li><li>Fractional leadership</li><li>Staff augmentation</li><li>Subcontracting</li><li>Prime-contractor teaming</li></ul></div>
    <div><h3>Company</h3><ul><li><a href="/">Home</a></li><li><a href="/capabilities">Services</a></li><li><a href="/government-contracting">Work With Us</a></li><li><a href="/about">About</a></li><li><a href="/contact">Contact</a></li></ul></div>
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
pillar_cards = "".join(f'''<a class="pillar reveal" href="/capabilities#{pid}">{icon(ic)}<h3>{e(t)}</h3><p>{e(d)}</p>{ul(items)}<span class="link-arrow">Explore</span></a>''' for pid, t, ic, d, items in PILLARS)
PIPE = [("Discover", "Goals, risks, requirements"), ("Design", "Architecture and AI approach"), ("Build", "Software, data, and AI"),
        ("Verify", "Tests, evals, accessibility"), ("Secure", "Vulnerability and guardrails"), ("Launch", "Release with confidence"), ("Maintain", "Support and continuous improvement")]
pipe_html = "".join(f'<li style="--i:{i}"><span class="dot"></span><div><strong>{e(a)}</strong><small>{e(b)}</small></div><span class="ok" aria-hidden="true">✓</span></li>' for i, (a, b) in enumerate(PIPE))

HOME = f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="badge"><span class="pulse"></span>AI · Software Engineering · Assurance</p>
      <h1>Intelligent software, <span class="grad">engineered to be trusted.</span></h1>
      <p class="lead">NoorSync builds, modernizes, and secures software and AI systems for growing businesses and public organizations. Senior expertise, disciplined engineering, and results you can measure.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="/contact">Start a Project</a>
        <a class="btn btn-ghost" href="/capabilities">Explore Services</a>
      </div>
      <ul class="trust-row" aria-label="Credentials">
        <li>Enterprise-grade delivery</li><li>AI-first engineering</li><li>Security by design</li><li>Global, remote-first</li>
      </ul>
    </div>
    <div class="hero-visual" aria-hidden="true">
      <div class="console">
        <div class="console-bar"><span></span><span></span><span></span><em>noorsync / delivery-pipeline</em></div>
        <ol class="pipe">{pipe_html}</ol>
        <div class="console-foot"><span class="pulse"></span>Built, verified, secured, and maintained.</div>
      </div>
    </div>
  </div>
</section>

<section class="section video-section">
  <div class="wrap narrow-wide">
    <div class="section-head center-head">
      <p class="eyebrow">Meet NoorSync</p>
      <h2>See NoorSync in action</h2>
    </div>
    <div class="video-frame reveal">
      <video id="intro-video" controls playsinline preload="metadata" poster="/assets/video/poster.jpg" aria-label="NoorSync introduction video">
        <source src="/assets/video/noorsync-intro.mp4" type="video/mp4">
        <track kind="captions" src="/assets/video/noorsync-intro.vtt" srclang="en" label="English" default>
        Your browser does not support video. <a href="/assets/video/noorsync-intro.mp4">Download the video</a>.
      </video>
    </div>
    <div class="chapters" role="group" aria-label="Jump to a chapter"><button type="button" class="chap" data-t="0">Intro</button><button type="button" class="chap" data-t="7.45">Who we are</button><button type="button" class="chap" data-t="11.62">AI Solutions</button><button type="button" class="chap" data-t="15.91">Software</button><button type="button" class="chap" data-t="19.97">Quality &amp; Security</button><button type="button" class="chap" data-t="24.24">Talent</button><button type="button" class="chap" data-t="27.14">How we deliver</button><button type="button" class="chap" data-t="35.55">Get started</button></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">What we do</p>
      <h2>Four ways we move your technology forward</h2>
      <p class="muted">From the first AI idea to a secure, tested release, one accountable partner across the full lifecycle. Delivered by senior specialists and vetted partners.</p>
    </div>
    <div class="pillar-grid">{pillar_cards}</div>
    <div class="pkg-banner reveal"><div><strong>New: fixed-price starter packages.</strong> <span class="muted">AI Readiness Assessment, Quality &amp; Automation Audit, and AI Assistant Pilot.</span></div><a class="btn btn-ghost" href="/packages">See packages</a></div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    <div class="reveal">
      <p class="eyebrow">AI, done responsibly</p>
      <h2>Move fast on AI without betting the business</h2>
      <p class="muted">Most AI projects stall between demo and production. We help you pick the right use cases, build assistants and automations on your own data, and prove they are accurate, safe, and compliant before customers ever see them.</p>
      <a class="btn btn-ghost" href="/capabilities#ai-solutions">See AI Solutions</a>
    </div>
    <div class="panel reveal">
      {ul(["Identify high-value AI use cases and quick wins", "Build assistants and knowledge search on your data", "Automate repetitive workflows with AI agents", "Evaluate accuracy, bias, and hallucination risk", "Guardrails against prompt injection and data leakage"])}
      <div class="chips"><span>OpenAI</span><span>Claude</span><span>LangChain</span><span>RAG</span><span>DeepEval</span><span>RAGAS</span></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <p class="eyebrow">Why NoorSync</p>
      <h2>Built on discipline. Measured by outcomes.</h2>
      <p class="muted">Our leadership brings years of experience running complex, high-stakes operations, alongside hands-on engineering on enterprise healthcare, financial, and federal systems. The people who scope your engagement are the people who deliver it.</p>
      <a class="link-arrow" href="/about">How we work</a>
    </div>
    <div class="feature-grid reveal">
      <div><h3>Senior-led</h3><p>No hand-offs to junior staff. Direct access to decision-makers.</p></div>
      <div><h3>Quality built in</h3><p>Testing and security are part of every build, not an afterthought.</p></div>
      <div><h3>Transparent</h3><p>Clear scope, regular status, and evidence you can share with leadership.</p></div>
      <div><h3>Flexible</h3><p>Fixed projects, retainers, embedded specialists, or subcontracts.</p></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Industries</p>
      <h2>Trusted where reliability matters</h2>
      <p class="muted">Enterprise-grade practices for regulated, high-stakes environments, in every region we serve.</p>
    </div>
    <div class="pill-grid">{"".join(f"<span>{e(x)}</span>" for x in ["Healthcare and insurance", "Financial services and fintech", "SaaS and technology", "Government and public sector", "Utilities and energy", "E-commerce and retail", "AI and machine learning products", "Public safety"])}</div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="gov-card reveal">
      <div>
        <p class="eyebrow">Commercial or government</p>
        <h2>Direct engagements, subcontracts, or teaming</h2>
        <p class="muted">Hire NoorSync directly for a project or partnership, or bring us in as a subcontractor or teaming partner on enterprise and government programs worldwide. Registered in SAM.gov for U.S. federal work.</p>
      </div>
      <a class="btn btn-primary" href="/government-contracting">Ways to Work With Us</a>
    </div>
  </div>
</section>
{cta_band("Have a project in mind?", "Tell us what you are building, modernizing, or trying to automate. We reply within one business day.")}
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
    <p class="eyebrow">Services</p>
    <h1>AI, software engineering, and assurance</h1>
    <p class="lead">One accountable partner from idea to secure release, delivered by senior specialists and vetted partners.</p>
    <nav class="toc" aria-label="On this page">
      <a href="#ai-solutions">AI Solutions</a><a href="#software-engineering">Software Engineering</a><a href="#assurance">Quality &amp; Security</a><a href="#talent">IT Talent &amp; Delivery</a><a href="#toolkit">Technology</a><a href="#deliverables">Deliverables</a>
    </nav>
  </div>
</section>

<section class="section" id="ai-solutions">
  <div class="wrap split">
    <div>{icon("spark")}<p class="eyebrow">AI Solutions</p><h2>Put AI to work, safely</h2><p class="muted">From strategy to production: we find where AI pays off, build it on your data, and prove it is accurate, safe, and compliant.</p><figure class="loop-fig"><video class="loop" src="/assets/video/ai-solutions.mp4" poster="/assets/video/ai-solutions.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">An AI assistant summarizing support tickets with cited sources</figcaption></figure></div>
    <div class="panel">{ul(["AI readiness assessment and use-case roadmap", "Custom AI assistants and chatbots", "Retrieval-augmented generation (RAG) on your documents and data", "Workflow automation and AI agents", "Document processing and data extraction", "LLM evaluation: accuracy, hallucination, bias, toxicity", "Red-teaming, prompt-injection and data-leakage testing", "Guardrails, monitoring, and drift detection", "AI governance policies and responsible-AI documentation", "Team enablement and AI training"], "checks cols-2")}</div>
  </div>
</section>

<section class="section alt" id="software-engineering">
  <div class="wrap split">
    <div>{icon("code")}<p class="eyebrow">Software Engineering</p><h2>Modern software, built to last</h2><p class="muted">Web applications, integrations, and cloud pipelines engineered with testing, accessibility, and security built in from day one.</p><figure class="loop-fig"><video class="loop" src="/assets/video/software-engineering.mp4" poster="/assets/video/software-engineering.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">Code being written and deployed to the cloud</figcaption></figure></div>
    <div class="panel">{ul(["Web application development", "Customer and employee portals", "Legacy application modernization", "REST APIs and system integrations", "Cloud migration and infrastructure as code", "CI/CD pipelines and DevOps automation", "Data pipelines, reporting, and dashboards", "Accessibility-first front-end engineering", "Technical architecture and code reviews", "Maintenance and continuous improvement"], "checks cols-2")}</div>
  </div>
</section>

<section class="section" id="assurance">
  <div class="wrap">
    <div class="section-head">{icon("shield")}<p class="eyebrow">Quality and Security Assurance</p><h2>Proof that it works, before your users find out</h2><p class="muted">Independent verification across functionality, performance, accessibility, and security, with evidence leadership and auditors can rely on.</p><div class="loop-wide"><figure class="loop-fig"><video class="loop" src="/assets/video/assurance.mp4" poster="/assets/video/assurance.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">Automated tests passing a release quality gate</figcaption></figure></div></div>
  </div>
</section>

<section class="section alt" id="qa">
  <div class="wrap split">
    <div><p class="eyebrow">Quality practice</p><h2>Software Quality Engineering</h2><p class="muted">Risk-based planning, disciplined execution, and reporting that tells stakeholders whether a release is ready.</p></div>
    <div class="panel">{ul(["QA strategy and test planning", "Risk-based testing", "Requirements analysis and traceability", "Functional, integration, system, and regression testing", "Exploratory and user acceptance testing support", "Defect lifecycle management", "Release readiness assessments", "Test reporting and quality metrics", "AI-augmented test planning and coverage analysis", "Quality strategy for AI-powered and LLM-based systems", "Prompt quality review and acceptance criteria definition", "AI model output validation and behavioral testing"], "checks cols-2")}</div>
  </div>
</section>

<section class="section" id="automation">
  <div class="wrap split">
    <div><p class="eyebrow">Automation practice</p><h2>Test Automation</h2><p class="muted">Maintainable frameworks that run in your pipeline and produce evidence your team trusts.</p></div>
    <div class="panel">{ul(["Automation strategy and feasibility assessments", "Page Object Model and reusable framework architecture", "Data-driven, hybrid, BDD, and TDD approaches where appropriate", "UI and API automation", "Regression suite development", "Cross-browser and cross-device testing", "Test data management", "Parallel and scheduled execution", "CI/CD pipeline integration", "Failure evidence, logging, screenshots, and reporting", "AI-assisted test generation and self-healing selectors", "LLM-driven test case synthesis from requirements", "Automated regression for AI model outputs and embeddings", "Continuous evaluation pipelines for generative AI"], "checks cols-2")}</div>
  </div>
</section>

<section class="section alt" id="toolkit">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Technology</p><h2>Technology we work with</h2><p class="muted">We adapt to the stack your team already uses.</p></div>
    <div class="toolkit">{toolkit_html}</div>
  </div>
</section>

<section class="section" id="ai-quality">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">AI quality practice</p><h2>AI and LLM Quality Assurance</h2><p class="muted">As AI systems move into production, quality engineering has to evolve beyond traditional testing. NoorSync applies structured evaluation to LLM outputs, RAG pipelines, agentic workflows, and generative AI features so they are accurate, safe, reliable, and aligned with intended behavior.</p></div>
    <div class="grid-3">{ai_html}</div>
  </div>
</section>

<section class="section alt" id="a11y-perf">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Beyond functional testing</p><h2>Accessibility, Performance, and AI System Validation</h2></div>
    <div class="grid-3">
      <article class="card">{icon("a11y")}<h3>Accessibility</h3><p>Testing against international accessibility standards, using automated scanners and assistive technology.</p></article>
      <article class="card">{icon("perf")}<h3>Performance</h3><p>Load, reliability, and throughput testing against realistic workloads.</p></article>
      <article class="card">{icon("ai")}<h3>AI System Validation</h3><p>Quality, safety, and fairness checks for LLM outputs, RAG pipelines, recommendation engines, and generative features.</p></article>
    </div>
  </div>
</section>

<section class="section" id="talent">
  <div class="wrap split">
    <div>{icon("team")}<p class="eyebrow">IT Talent and Delivery</p><h2>Senior people, organized delivery</h2><p class="muted">Specialists embedded in your team when you need capacity, and delivery leadership that keeps schedules, risks, and stakeholders aligned.</p>{ul(["IT staff augmentation: engineers, QA, analysts, PMs", "Fractional engineering, QA, and AI leadership", "Subcontracting and teaming for larger programs"])}<figure class="loop-fig"><video class="loop" src="/assets/video/talent.mp4" poster="/assets/video/talent.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">Project tasks moving across a delivery board</figcaption></figure></div>
    <div class="panel">{ul(["Schedule and milestone coordination", "Risk, issue, dependency, and action item tracking", "Meeting coordination and follow-up", "Status reports and executive summaries", "Stakeholder communications", "Documentation management", "Resource and subcontractor coordination", "Operational process development", "Contract administration support", "AI project quality governance and evaluation planning", "Responsible AI checklist coordination", "AI risk and compliance tracking"], "checks cols-2")}</div>
  </div>
</section>

<section class="section alt" id="deliverables">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Engagement outputs</p><h2>Deliverables</h2></div>
    <div class="pill-grid">{"".join(f"<span>{e(x)}</span>" for x in ["Solution architecture and roadmaps", "Working software and source code", "AI assistants and automations", "Test strategies and test plans", "Requirements traceability matrices", "Manual and automated test cases", "Automation frameworks and scripts", "Defect reports", "Test execution reports", "Accessibility findings", "Performance test findings", "Release readiness summaries", "Risk and action item registers", "Project status reports", "Technical and process documentation", "LLM and AI evaluation reports", "RAG pipeline quality assessments", "AI behavioral test suites", "Responsible AI documentation"])}</div>
  </div>
</section>
{cta_band("Ready to build something reliable?", "Tell us about your AI idea, software project, modernization, or staffing need. We reply within one business day.")}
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
FACTS = [("Legal name", "NoorSync LLC"), ("Entity type", "Limited Liability Company (California, USA)"),
         ("UEI", "QWFADGY7HNV8"), ("CAGE code", "248H6"), ("SAM.gov", "Active registration, all awards"),
         ("NAICS", "541511, 541512, 541513, 541519, 541611"), ("PSC", "DA01"),
         ("Service area", "Worldwide, remote-first"), ("Email", EMAIL), ("Website", "noorsync.com")]

def cards(rows):
    return "".join(f'<article class="card"><h3>{e(t)}</h3><p>{e(d)}</p></article>' for t, d in rows)

CONTRACT = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Work with us</p>
    <h1>Flexible ways to work together</h1>
    <p class="lead">Engage NoorSync the way that fits your organization: a defined project, an ongoing partnership, embedded specialists, or a subcontract on a larger program, for enterprises and public-sector clients worldwide.</p>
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
    <div class="panel">{ul(["Software quality assurance and independent testing", "Test automation framework development", "UI, API, database, and regression testing", "Accessibility and compliance testing", "CI/CD quality integration", "QA documentation and release readiness reporting", "AI and LLM quality assurance and evaluation", "RAG pipeline validation and prompt safety testing", "Program and project coordination", "Stakeholder communications and operational support"], "checks cols-2")}</div>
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
      <h3>Download NoorSync LLC's capability statement</h3>
      <p class="muted">One page with our core competencies, differentiators, and company data including UEI, CAGE, and NAICS codes.</p>
      <div class="btn-row"><a class="btn btn-primary" href="/assets/NoorSync-Capability-Statement.pdf" download>Download PDF</a><a class="btn btn-ghost" href="/contact?type=capability">Ask a question</a></div>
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
    <h1>A technology partner built on trust</h1>
    <p class="lead">NoorSync is a technology services company built on one principle: every engagement gets direct senior attention, disciplined engineering, and clear, accountable communication from start to finish.</p>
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
      <p class="muted">When in scope, we test against applicable accessibility and security requirements, including international accessibility standards, OWASP-informed security practices, and client-defined controls.</p>
    </div>
  </div>
</section>
{cta_band()}
'''


# ---------------------------------------------------------------- PACKAGES
PKGS = [
    ("spark", "AI Readiness Assessment", "2 weeks", "Find where AI will pay off in your business, and what it takes to do it safely.",
     ["Stakeholder interviews and process review", "Prioritized AI use cases with value and effort scoring", "Data, security, and compliance readiness review", "Recommended architecture and tools", "90-day roadmap and executive readout"], "ai-readiness"),
    ("shield", "Quality & Automation Audit", "2 to 3 weeks", "A clear picture of your software quality, and a working start on automation.",
     ["Current-state assessment of testing and release process", "Risk-based test strategy", "Pilot automation suite for your most critical flows", "CI/CD quality-gate plan", "Findings report with prioritized recommendations"], "qa-audit"),
    ("code", "AI Assistant Pilot", "4 to 6 weeks", "A working AI assistant on your own data, tested and ready for real users.",
     ["Use-case definition and success criteria", "Assistant built on your documents or data (RAG)", "Accuracy, safety, and hallucination evaluation", "Guardrails, monitoring, and access controls", "Handoff, documentation, and scale-up plan"], "ai-pilot"),
]
pkg_cards = "".join(f'''<article class="pkg reveal">{icon(ic)}<p class="eyebrow">{e(dur)} · Fixed price</p><h3>{e(t)}</h3><p class="muted">{e(d)}</p><p class="pkg-sub">What you get</p>{ul(items)}<a class="btn btn-primary" href="/contact?type=package&amp;pkg={slug}">Request this package</a></article>''' for ic, t, dur, d, items, slug in PKGS)
PACKAGES = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Packages</p>
    <h1>Start fast with a fixed-price package</h1>
    <p class="lead">Clear scope, a fixed price, and concrete deliverables in weeks, not months. Each package is quoted after a free 30-minute discovery call.</p>
  </div>
</section>
<section class="section">
  <div class="wrap"><div class="pkg-grid">{pkg_cards}</div></div>
</section>
<section class="section alt">
  <div class="wrap split">
    <div><p class="eyebrow">After the package</p><h2>Keep the momentum</h2><p class="muted">Most packages lead naturally into a build, an ongoing partnership, or embedded specialists. You decide, with a clear plan and no lock-in.</p></div>
    <div class="feature-grid">
      <div><h3>Build</h3><p>Turn the roadmap into working software and AI.</p></div>
      <div><h3>Partner</h3><p>Ongoing engineering, QA, and AI support on retainer.</p></div>
      <div><h3>Embed</h3><p>Senior specialists inside your team.</p></div>
      <div><h3>Maintain</h3><p>Monitoring, updates, and continuous improvement.</p></div>
    </div>
  </div>
</section>
{{cta_band("Not sure which package fits?", "Book a free 30-minute discovery call. We will recommend the right starting point.")}}
'''

# ---------------------------------------------------------------- CONTACT
OPP = [("package", "Starter package"), ("commercial", "Commercial project"), ("government", "Government opportunity"), ("teaming", "Prime contractor teaming"),
       ("subcontracting", "Subcontracting"), ("staffaug", "Staff augmentation"), ("capability", "Capability statement request"), ("general", "General inquiry")]
FAQ = [("What types of engagements does NoorSync support?", "Fixed-scope projects, ongoing retainers, fractional leadership, staff augmentation, assessments, subcontracting, and prime-contractor teaming."),
       ("Is NoorSync available for government contracting?", "Yes. NoorSync supports federal, state, and local agencies and prime contractors through subcontracting, teaming, task order support, and staff augmentation."),
       ("How quickly can NoorSync begin an engagement?", "We confirm every inquiry within one business day and can usually start soon after scope and terms are agreed. Ask about your specific timeline."),
       ("Where does NoorSync work?", "Everywhere. NoorSync is remote-first and works with clients across time zones worldwide, on site when an engagement needs it."),
       ("How do I request a capability statement?", "Choose “Capability statement request” in the form or email hello@noorsync.com.")]
svc_checks = "".join(f'<label class="check"><input type="checkbox" name="services" value="{e(x)}"><span>{e(x)}</span></label>' for x in SERVICE_OPTIONS)

CONTACT = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Contact</p>
    <h1>Let's discuss your requirement</h1>
    <p class="lead">Tell us about your AI idea, software project, modernization, testing need, staffing gap, RFP, or teaming opportunity.</p>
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
          <li>Serving clients worldwide</li>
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
    ("index.html", "/", "NoorSync | AI, Software Engineering and Assurance", "NoorSync builds, modernizes, and secures software and AI systems for growing businesses and public organizations: AI solutions, software engineering, quality and security assurance, and IT talent.", HOME, "/"),
    ("capabilities.html", "/capabilities", "Services | NoorSync", "AI solutions, software engineering, quality and security assurance, and IT talent and delivery from NoorSync LLC.", CAPS, "/capabilities"),
    ("government-contracting.html", "/government-contracting", "Work With Us | NoorSync", "Project, retainer, staff augmentation, subcontracting, and teaming engagements with NoorSync LLC for commercial and government teams.", CONTRACT, "/government-contracting"),
    ("packages.html", "/packages", "Packages | NoorSync", "Fixed-price starter packages from NoorSync: AI Readiness Assessment, Quality & Automation Audit, and AI Assistant Pilot.", PACKAGES, "/packages"),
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
