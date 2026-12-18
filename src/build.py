#!/usr/bin/env python3
"""Builds the NoorSync static site into the repo root.
Run:  python3 src/build.py   (from the repo root)
Edit content in this file, rebuild, commit, push."""
from pathlib import Path
import html, datetime, re, hashlib

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://noorsync.com"
EMAIL = "hello@noorsync.com"
LINKEDIN = "https://www.linkedin.com/company/noorsync"
YEAR = datetime.date.today().year
def ver(f): return hashlib.md5((ROOT / f).read_bytes()).hexdigest()[:8]
CSS_V, JS_V = ver("assets/style.css"), ver("assets/main.js")

NAV = [("/services", "Services"), ("/industries", "Industries"), ("/government", "Government"),
       ("/work", "Our Work"), ("/work-with-us", "Work With Us"), ("/about", "About")]

PILLARS = [
    ("consulting", "Technology consulting", "plan",
     "Decide what to keep, what to replace and where to invest first.",
     ["Process and system reviews", "Modernization roadmaps", "Program and project management"]),
    ("software-engineering", "Software and mobile apps", "code",
     "Build a new product or modernize an application your customers already use.",
     ["Web portals and applications", "iOS and Android development", "APIs and integrations"]),
    ("cloud", "Cloud, data and operations", "cicd",
     "Move systems to the cloud, connect data sources and keep applications running.",
     ["Cloud migration and DevOps", "Data pipelines and reporting", "Maintenance and support"]),
    ("ai-solutions", "AI and automation", "spark",
     "Reduce repetitive work and help staff find answers in your documents.",
     ["Workflow automation", "AI assistants and search", "AI evaluation and governance"]),
    ("assurance", "Quality and security", "shield",
     "Find defects, accessibility barriers and security risks before a release.",
     ["Test automation", "Accessibility reviews", "Security and performance testing"]),
    ("talent", "IT staffing and teams", "team",
     "Fill a skills gap, add a specialist or bring in a team to deliver a project.",
     ["Staff augmentation", "Dedicated project teams", "Fractional technology leadership"]),
]
SERVICE_OPTIONS = ["Technology consulting", "Project or program management", "Web or software development",
                   "iOS and Android development", "Modernization and integrations", "Cloud and DevOps",
                   "Data and reporting", "Maintenance and support", "AI strategy and solutions",
                   "AI evaluation and governance", "Test automation and QA", "Accessibility testing",
                   "Security testing", "Staff augmentation"]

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
             text="Tell us about your technology project, support needs or staffing plans, or a subcontracting or teaming opportunity."):
    return f'''
<section class="section">
  <div class="wrap">
    <div class="cta-band">
      <div>
        <h2>{e(title)}</h2>
        <p>{e(text)}</p>
      </div>
      <div class="btn-row">
        <a class="btn btn-primary" href="/contact?type=consultation">Request a consultation</a>
        <a class="btn btn-ghost" href="/work-with-us">Ways to Work With Us</a>
      </div>
    </div>
  </div>
</section>'''

def page(path, title, desc, body, active=None):
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{e(t)}</a>' for h, t in NAV)
    canonical = SITE + ("" if path == "/" else path)
    caps = "".join(f'<li><a href="/services#{p[0]}">{e(p[1])}</a></li>' for p in PILLARS)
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
<link rel="apple-touch-icon" href="/assets/brand/noorsync-icon.png">
<meta property="og:image" content="{SITE}/assets/brand/noorsync-banner-1584x396.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={CSS_V}">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"ProfessionalService","name":"NoorSync LLC","url":"{SITE}","email":"{EMAIL}","areaServed":"US","address":{{"@type":"PostalAddress","addressLocality":"Sacramento","addressRegion":"CA","addressCountry":"US"}},"description":"Technology consulting, software and mobile development, cloud services, AI automation, quality assurance and IT staffing."}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="NoorSync home"><img src="/assets/brand/noorsync-logo-dark.svg" alt="NoorSync" width="150" height="38"></a>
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
      <a class="brand" href="/" aria-label="NoorSync home"><img src="/assets/brand/noorsync-logo-dark.svg" alt="NoorSync" width="150" height="38"></a>
      <p class="muted"><strong style="color:var(--text)">One partner for technology and talent.</strong><br>Consulting · Engineering · Staffing</p>
      <ul class="contact-list">
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>Serving clients worldwide</li>
      </ul>
    </div>
    <div><h3>Services</h3><ul>{caps}<li><a href="/ai-assurance">AI assurance</a></li><li><a href="/mobile">iOS and Android</a></li><li><a href="/services#toolkit">Technology</a></li></ul></div>
    <div><h3>Engagement models</h3><ul><li>Fixed-scope projects</li><li>Ongoing retainers</li><li>Fractional leadership</li><li>Staff augmentation</li><li>Subcontracting</li><li>Prime-contractor teaming</li></ul></div>
    <div><h3>Company</h3><ul>{"".join(f'<li><a href="{h}">{e(t)}</a></li>' for h,t in NAV)}<li><a href="/insights">Insights</a></li><li><a href="/packages">Packages</a></li><li><a href="/products">Products</a></li><li><a href="/contact">Contact</a></li></ul></div>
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
pillar_cards = "".join(f'''<a class="pillar reveal" href="/services#{pid}">{icon(ic)}<h3>{e(t)}</h3><p>{e(d)}</p>{ul(items[:3])}<span class="link-arrow">Explore</span></a>''' for pid, t, ic, d, items in PILLARS)
PATHS = [
    ("Plan a modernization", "Review existing systems and set priorities", "/services#consulting"),
    ("Build a product", "Web, mobile and connected services", "/services#software-engineering"),
    ("Extend my team", "Specialists and project teams", "/services#talent"),
    ("Support a government bid", "Subcontracting and teaming", "/government"),
]
path_links = "".join(f'<a href="{url}"><span><strong>{title}</strong><small>{detail}</small></span><span aria-hidden="true">↗</span></a>' for title, detail, url in PATHS)

HABIT_DEMO = """
<div class="panel habit-demo">
  <p class="eyebrow">Habitics · Interactive example</p>
  <h3>Make more time for reading</h3>
  <p class="muted">Check off each step to try a daily check-in.</p>
  <label><input type="checkbox"> Pick a book after dinner</label>
  <label><input type="checkbox"> Read for ten minutes</label>
  <label><input type="checkbox"> Set out tomorrow’s book</label>
  <progress max="3" value="0" aria-label="Daily progress"></progress>
  <output>0 of 3 complete</output>
</div>"""

HOME = f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">Technology services for business and government</p>
      <h1>One partner for <span class="grad">technology and talent.</span></h1>
      <p class="lead">NoorSync helps you plan technology investments, build web and mobile applications, and run the systems behind them. Bring us a project or add specialists to your team.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="/contact?type=consultation">Talk to our team</a>
        <a class="btn btn-ghost" href="#services">Explore services</a>
      </div>
    </div>
    <nav class="buyer-paths" aria-label="Project goals">
      <p class="eyebrow">How can we help?</p>{path_links}
    </nav>
  </div>
</section>

<section class="section alt" id="services">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">What we do</p>
      <h2>Technology services from planning through support</h2>
      <p class="muted">Start with one service or combine several under a single project lead.</p>
    </div>
    <div class="pillar-grid">{pillar_cards}</div>
    <div class="pkg-banner reveal"><div><strong>Choose how we work together.</strong> <span class="muted">A defined project, ongoing support or extra hands on your team.</span></div><a class="btn btn-ghost" href="/work-with-us">Compare options</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <p class="eyebrow">Why NoorSync</p>
      <h2>Built on discipline. Measured by outcomes.</h2>
      <p class="muted">NoorSync pairs disciplined program management with hands-on engineering for enterprise, healthcare, financial, and government systems. The people who scope your engagement are the people who deliver it.</p>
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
      <h2>Where we can help</h2>
      <p class="muted"><a href="/industries">See example projects by industry</a></p>
    </div>
    <div class="pill-grid">{"".join(f"<span>{e(x)}</span>" for x in ["Healthcare and insurance", "Financial services and fintech", "SaaS and technology", "Government and public sector", "Utilities and energy", "E-commerce and retail", "AI and machine learning products", "Public safety"])}</div>
  </div>
</section>

<section class="section alt">
  <div class="wrap split">
    <div><p class="eyebrow">Built by NoorSync</p><h2>Habitics</h2>
      <p class="lead">An AI coach that turns a goal into small daily actions. Choose a plan, check in and adjust it as life changes.</p>
      <div class="btn-row"><a class="btn btn-primary" href="/work">Read the case study</a><a class="btn btn-ghost" href="/products">Explore products</a></div>
    </div>
    {HABIT_DEMO}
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

{cta_band("Have a project in mind?", "Tell us what you are building, modernizing, or trying to automate. We reply within one business day.")}
'''

# ---------------------------------------------------------------- CAPABILITIES
TOOLKIT = [
    ("Languages", "Python, Java, JavaScript, TypeScript, SQL, Bash"),
    ("Application development", "React, Next.js, Node.js, Python (FastAPI, Django), Java (Spring Boot), REST and GraphQL APIs"),
    ("AI and machine learning", "OpenAI, Claude, Azure OpenAI, LangChain, LlamaIndex, vector databases, embeddings, RAG"),
    ("AI evaluation and safety", "DeepEval, RAGAS, TruLens, Giskard, PromptFoo, LangSmith / LangFuse, OpenAI Evals"),
    ("Cloud and infrastructure", "AWS, Microsoft Azure, Docker, Kubernetes, Terraform, serverless"),
    ("CI/CD and DevOps", "GitHub Actions, Azure DevOps, GitLab CI, Jenkins, ArgoCD, SonarQube"),
    ("Data and analytics", "PostgreSQL, MySQL, SQL Server, Oracle, dbt, pandas, Power BI"),
    ("Test automation", "Playwright, Selenium, Cypress, Appium, Rest Assured, Postman, pytest, JUnit"),
    ("Performance and security", "k6, JMeter, OWASP ZAP, Burp Suite, Snyk, Trivy"),
    ("Delivery and collaboration", "Jira, Confluence, Azure Boards, Git, GitHub, Microsoft Teams"),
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
    <h1>Consulting, engineering and IT staffing</h1>
    <p class="lead">Work with one team from the first system review to ongoing support, or bring in specialists for a specific need.</p>
    <nav class="toc" aria-label="On this page">
      {"".join(f'<a href="#{item[0]}">{item[1]}</a>' for item in PILLARS)}
      <a href="#toolkit">Technology</a><a href="/packages">Packages</a>
    </nav>
  </div>
</section>
<section class="section" id="consulting">
  <div class="wrap split">
    <div>{icon("plan")}<p class="eyebrow">Technology consulting</p><h2>Decide where to start</h2>
    <p class="muted">We map the work your staff do today, identify delays and compare options for improving or replacing older systems.</p></div>
    <div class="panel"><h3>What you take away</h3>{ul(["A map of systems, dependencies and manual steps", "Options with trade-offs and delivery risks", "A phased plan with milestones, owners and acceptance criteria"])}
    <a class="link-arrow" href="/contact?type=consultation">Request a consultation</a></div>
  </div>
</section>
<section class="section alt" id="software-engineering">
  <div class="wrap split">
    <div>{icon("code")}<p class="eyebrow">Software Engineering</p><h2>Web and mobile development</h2><p class="muted">We build web, iOS and Android apps and the APIs behind them.</p>{ul(['iOS and Android app development', 'Web applications and customer portals', 'MVPs and new product builds', 'Legacy modernization', 'APIs and system integrations', 'Cloud migration and DevOps', 'Data pipelines and dashboards'])}<a class="link-arrow" href="/mobile">Explore mobile development</a></div>
    <div><figure class="loop-fig"><video class="loop" src="/assets/video/software-engineering.mp4" poster="/assets/video/software-engineering.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">Code being written and deployed to the cloud</figcaption></figure></div>
  </div>
</section>

<section class="section" id="cloud">
  <div class="wrap split">
    <div>{icon("cicd")}<p class="eyebrow">Cloud, data and operations</p><h2>Keep systems connected and available</h2>
    <p class="muted">We plan cloud migrations around your operating hours, connect data across applications and set up monitoring so the team knows when something breaks.</p></div>
    <div class="panel"><h3>Migration and ongoing support</h3>{ul(["AWS and Azure migration planning", "Automated deployments and rollback procedures", "Data integration, dashboards and reporting", "Application maintenance and incident support"])}
    <a class="link-arrow" href="/packages">Explore support options</a></div>
  </div>
</section>
<section class="section alt" id="ai-solutions">
  <div class="wrap split">
    <div>{icon("spark")}<p class="eyebrow">AI and automation</p><h2>Put AI to work, safely</h2><p class="muted">We find where AI pays off, build it on your data, and check its answers against your policies and examples.</p>{ul(['AI readiness assessments and roadmaps', 'AI assistants, chatbots, and knowledge search (RAG)', 'Workflow automation and AI agents', 'Document processing and data extraction', 'Evaluation, red-teaming, and guardrails', 'AI governance and team enablement'])}</div>
    <div><figure class="loop-fig"><video class="loop" src="/assets/video/ai-solutions.mp4" poster="/assets/video/ai-solutions.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">An AI assistant summarizing support tickets with cited sources</figcaption></figure></div>
  </div>
</section>

<section class="section" id="assurance">
  <div class="wrap split">
    <div>{icon("shield")}<p class="eyebrow">Quality and security</p><h2>Check readiness before release</h2><p class="muted">Independent verification across functionality, performance, accessibility, and security, with evidence leadership can rely on.</p>{ul(['Test strategy and independent verification (IV&V)', 'UI, API, and data test automation', 'Performance and reliability testing', 'Security and vulnerability testing', 'Accessibility and compliance testing', 'Release readiness and quality gates'])}<a class="link-arrow" href="/ai-assurance">Explore AI assurance</a></div>
    <div><figure class="loop-fig"><video class="loop" src="/assets/video/assurance.mp4" poster="/assets/video/assurance.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">Automated tests passing a release quality gate</figcaption></figure></div>
  </div>
</section>

<section class="section alt" id="talent">
  <div class="wrap split">
    <div>{icon("team")}<p class="eyebrow">IT staffing and teams</p><h2>Add specialists or a dedicated team</h2><p class="muted">Specialists embedded in your team when you need capacity, and leadership that keeps programs on schedule and visible.</p>{ul(['Senior IT staff augmentation', 'Dedicated delivery teams', 'Fractional engineering and AI leadership', 'Project and program management (PMO)', 'Agile delivery and change management', 'Ongoing maintenance and support'])}</div>
    <div><figure class="loop-fig"><video class="loop" src="/assets/video/talent.mp4" poster="/assets/video/talent.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">Project tasks moving across a delivery board</figcaption></figure></div>
  </div>
</section>

<section class="section" id="toolkit">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Technology</p><h2>Technology we work with</h2><p class="muted">We adapt to the stack your team already uses.</p></div>
    <div class="toolkit">{toolkit_html}</div>
  </div>
</section>
{cta_band("Ready to build something reliable?", "Tell us about your project, systems or staffing needs. We reply within one business day.")}
'''

# ---------------------------------------------------------------- CONTRACTING
COMMERCIAL = [("Project-based delivery", "Fixed-scope delivery of an AI solution, application, modernization, or quality initiative, with NoorSync accountable end to end."),
              ("Staff augmentation", "Senior engineers, AI specialists, QA leads, analysts, and project managers embedded in your team."),
              ("Retainer and ongoing support", "Continuous engineering, AI, quality, and maintenance support, scaled to your roadmap."),
              ("Assessment and advisory", "AI readiness, architecture, delivery, or quality assessments with a written roadmap.")]
GOV = [("Subcontracting", "A capable subcontractor for prime contractors on government technology and modernization programs."),
       ("Teaming", "Teaming partner for primes pursuing AI, software development, modernization, and assurance work."),
       ("Task orders", "RFQ and task order support for application development, AI, independent verification, and PMO work."),
       ("Staff augmentation", "Senior technical and program personnel to strengthen government program teams.")]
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
    <div class="section-head"><p class="eyebrow">Commercial contracts</p><h2>Senior expertise, on your terms</h2><p class="muted">For enterprises, technology companies, product teams, and consulting firms. Every engagement is scoped to fit your goals.</p></div>
    <div class="grid-4">{cards(COMMERCIAL)}</div>
    <p><a class="btn btn-ghost" href="/contact?type=commercial">Discuss a commercial engagement</a></p>
  </div>
</section>
<section class="section alt" id="government">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Government contracting</p><h2>Support for agencies and prime contractors</h2><p class="muted">NoorSync supports federal, state, and local agencies and prime contractors with AI, software engineering, independent verification, and program management.</p></div>
    <div class="grid-4">{cards(GOV)}</div>
    <p><a class="btn btn-ghost" href="/government">Explore government capabilities</a></p>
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
VALUES = [("Integrity", "We describe our qualifications and capacity accurately."), ("Excellence", "We engineer, test, and secure every deliverable to a high standard."),
          ("Accountability", "We communicate clearly and take ownership of every deliverable."), ("Partnership", "We work as one team with clients and partners.")]
STEPS = [("Understand the requirement", "Review business goals, technical scope, risks, delivery constraints, and acceptance criteria."),
         ("Design the solution", "Agree on architecture, integration needs, delivery plan, responsibilities, and quality gates."),
         ("Build and verify", "Deliver in short iterations, with testing, security, and evaluation built into every increment."),
         ("Launch with evidence", "Release with documented results, risks, and readiness that leadership can sign off on."),
         ("Maintain and improve", "Support, monitor, and improve the system, and transfer knowledge to your team.")]

def steps(rows):
    return '<ol class="steps">' + "".join(f'<li><span class="num">{i:02d}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(rows, 1)) + "</ol>"

ABOUT = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">About NoorSync</p>
    <h1>A technology partner for businesses and public agencies</h1>
    <p class="lead">NoorSync is a California technology services company. We advise teams on modernization, develop and support applications, and supply specialists for commercial and public-sector programs.</p>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div><p class="eyebrow">Who we are</p><h2>Founder-led delivery</h2>
      <p class="muted">NoorSync’s founder brings experience in healthcare and public-sector software testing, API automation and accessibility, with a background in psychology and security management. That experience shapes how we review software, from the rules behind a decision to what a user sees when something goes wrong.</p>
      <p class="muted">NoorSync is available for focused consulting, staff augmentation, subcontracting under established prime contractors, and teaming on larger opportunities.</p></div>
    <div class="stack">
      <div class="panel"><p class="eyebrow">Our mission</p><p>Help organizations build intelligent, reliable, and secure technology through disciplined engineering, clear communication, and accountable execution.</p></div>
      <div class="panel"><p class="eyebrow">Our vision</p><p>Give clients one team they can turn to as their systems, staffing and support needs change.</p></div>
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">What we stand for</p><h2>Our values</h2></div>
    <div class="grid-4">{cards(VALUES)}</div>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div><p class="eyebrow">Our team</p><h2>Senior specialists. Every engagement.</h2>
      <p class="muted">NoorSync brings together senior engineers, AI specialists, quality leads, and program managers, assembled around each client's goals and scaled as needs grow.</p>
      <p class="muted">The people who scope your engagement are the people who deliver it. No handoffs to junior staff and no diluted attention.</p></div>
    <div class="panel"><p class="eyebrow">Typical engagements</p>
      {ul(["AI readiness assessments and AI assistant pilots", "Web applications, portals, and MVPs, built and launched", "Legacy-to-cloud modernization with CI/CD", "Independent verification, performance, and security testing", "PMO, Agile delivery, and senior IT staff augmentation", "Ongoing support, maintenance, and continuous improvement"])}
    </div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">How we work</p><h2>A practical, transparent delivery approach</h2></div>
    {steps(STEPS)}
  </div>
</section>
{cta_band()}
'''


# ---------------------------------------------------------------- PACKAGES
PKG_PROJECTS = [
    ("shield", "AI Assurance Review", "Before release", "Check how your assistant handles real tasks and exceptions.",
     ["Evaluation scenarios", "Failure examples", "Release recommendation"], "ai-assurance"),
    ("code", "Mobile App Launch", "iOS and Android", "Take a core workflow from prototype to store submission.",
     ["Interactive prototype", "App and API integration", "Device testing and submission support"], "mobile"),
    ("spark", "AI Readiness Assessment", "2 weeks", "Find where AI pays off and how to adopt it safely.",
     ["Prioritized AI use cases", "Data and risk review", "90-day roadmap"], "ai-readiness"),
    ("spark", "AI Assistant Pilot", "4 to 6 weeks", "A working AI assistant on your own data.",
     ["Built on your documents (RAG)", "Accuracy and safety evaluation", "Guardrails and handoff"], "ai-pilot"),
    ("code", "Software Launch", "8 to 12 weeks", "Design, build, and launch a web application or MVP.",
     ["Product design and architecture", "Build, test, and deploy", "Launch support"], "software-launch"),
    ("shield", "Quality & Security Audit", "2 to 3 weeks", "Know exactly where your software is at risk.",
     ["Quality and security review", "Pilot test automation", "Prioritized fix plan"], "qa-audit"),
]
PKG_PROJECTS = sorted(PKG_PROJECTS, key=lambda row: ["software-launch", "mobile", "qa-audit", "ai-readiness", "ai-pilot", "ai-assurance"].index(row[-1]))
PKG_ONGOING = [
    ("team", "Dedicated Team", "Monthly", "Senior engineers, AI specialists, QA, and PMs embedded in your team.",
     ["Scale up or down monthly", "Your tools and processes", "One accountable lead"], "dedicated-team"),
    ("ops", "Care & Maintenance", "Monthly", "Keep your software and AI secure, current, and improving.",
     ["Monitoring and updates", "Security patches", "Continuous improvements"], "care-maintenance"),
]
def pkg_card(ic, t, dur, d, items, slug):
    return f'''<article class="pkg reveal">{icon(ic)}<p class="pkg-tag">{e(dur)}</p><h3>{e(t)}</h3><p class="muted">{e(d)}</p>{ul(items)}<a class="btn btn-ghost" href="/contact?type=package&amp;pkg={slug}">Request</a></article>'''
PACKAGES = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Packages</p>
    <h1>Clear packages for every stage</h1>
    <p class="lead">Choose a focused project or ongoing support. We’ll agree on scope, milestones and deliverables during a discovery call.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Fixed-scope projects</p><h2>Launch something specific</h2></div>
    <div class="pkg-grid">{"".join(pkg_card(*x) for x in PKG_PROJECTS)}</div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Partnerships · Monthly</p><h2>Keep the momentum going</h2></div>
    <div class="pkg-grid two">{"".join(pkg_card(*x) for x in PKG_ONGOING)}</div>
  </div>
</section>
{cta_band("Not sure where to start?", "Request a 30-minute discovery call and we will recommend the right package.")}
'''

# ---------------------------------------------------------------- CONTACT
OPP = [("consultation", "30-minute consultation"), ("package", "Starter package"), ("commercial", "Commercial project"), ("government", "Government opportunity"), ("teaming", "Prime contractor teaming"),
       ("subcontracting", "Subcontracting"), ("staffaug", "Staff augmentation"), ("capability", "Capability statement request"), ("general", "General inquiry")]
FAQ = [("What types of engagements does NoorSync support?", "Fixed-scope projects, ongoing retainers, fractional leadership, staff augmentation, assessments, subcontracting, and prime-contractor teaming."),
       ("Is NoorSync available for government contracting?", "Yes. NoorSync supports federal, state, and local agencies and prime contractors through subcontracting, teaming, task order support, and staff augmentation."),
       ("How quickly can NoorSync begin an engagement?", "We confirm every inquiry within one business day and can usually start soon after scope and terms are agreed. Ask about your specific timeline."),
       ("Where does NoorSync work?", "Everywhere. NoorSync is remote-first and works with clients across time zones worldwide, on site when an engagement needs it."),
       ("Where can I get your capability statement?", "Download it from the Work With Us page, or email hello@noorsync.com.")]
svc_checks = "".join(f'<label class="check"><input type="checkbox" name="services" value="{e(x)}"><span>{e(x)}</span></label>' for x in SERVICE_OPTIONS)

CONTACT = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Contact</p>
    <h1>Tell us about your project</h1>
    <p class="lead">Tell us about your project, staffing needs, support request or contracting opportunity.</p>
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
      <div id="meeting" hidden>
        <label>Preferred dates, times and time zone *<input name="availability" disabled placeholder="Two weekday mornings, Pacific time" maxlength="200"></label>
        <p class="fine">We’ll confirm a 30-minute call by email. This request does not reserve a time.</p>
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
            <li>Serving clients worldwide</li>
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
    ("Form delivery", "Contact form submissions are delivered to our inbox through Google Apps Script, run on NoorSync's own Google account. No third-party form service or advertising is involved."),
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

# Standalone pages share the existing site layout and navigation.
EXTRA_PAGES = []
def feature(slug, label, title, intro, section, rows, links, extra="", active=None):
    actions = "".join(f'<a class="btn btn-{"ghost" if i else "primary"}" href="{e(url)}">{e(text)}</a>'
                      for i, (text, url) in enumerate(links))
    content = f"""
<section class="page-hero"><div class="wrap narrow">
  <p class="eyebrow">{e(label)}</p><h1>{e(title)}</h1><p class="lead">{e(intro)}</p>
  <div class="btn-row">{actions}</div>
</div></section>
<section class="section"><div class="wrap">
  <div class="section-head"><h2>{e(section)}</h2></div>
  <div class="grid-3">{cards(rows)}</div>
  {extra}
</div></section>
{cta_band("Have a similar project in mind?", "Tell us which workflow you want to improve and what a successful result would look like.")}
"""
    path = "/" + slug
    EXTRA_PAGES.append((slug + ".html", path, title + " | NoorSync", intro, content, active or path))

feature("products", "Our products", "Habitics, an AI habit coach",
        "Turn a goal into a daily plan you can adjust. Habitics is available on the web. Apps for iOS and Android are in development.",
        "From a goal to a daily routine", [
            ("Choose a goal", "Describe what you want to change. Review the suggested habits and edit the timing or target."),
            ("Get a timely reminder", "Choose a gentle or direct coaching style. Reminders focus on habits still open and respect quiet hours."),
            ("Review your week", "Check off habits and look back at streaks and history to decide what to change next.")],
        [("Try Habitics", "https://www.habitics.com/"), ("Read the case study", "/work")],
        f'<div class="demo-wrap">{HABIT_DEMO}</div>')

feature("work", "Our work · In-house product", "How we designed Habitics",
        "A goal like “read more” leaves the next step unclear. We built Habitics to help people decide what to do today and when to do it.",
        "Three decisions behind the product", [
            ("Keep the user in control", "The AI proposes small steps. Users can change the target or drop suggestions that don’t fit their schedule."),
            ("Make reminders conditional", "A completed habit should never trigger another reminder that day. Quiet hours take priority over the planned time."),
            ("Make progress visible", "A daily check-in updates the habit history. A reader can look back at the week and decide whether ten pages a day is realistic.")],
        [("Visit Habitics", "https://www.habitics.com/"), ("See the product", "/products")],
        f"""<div class="split demo-wrap"><div><h2>Try a day in the plan</h2>
        <p>This local example shows how check-ins work. Nothing is sent to Habitics.</p>
        <p>One test for a coach like this is to mark a habit complete just before a reminder is due. Does the system still send the reminder?</p>
        <a href="/insights">Read our testing guide</a></div>{HABIT_DEMO}</div>""")

feature("mobile", "Software engineering", "iOS and Android app development",
        "Bring a customer portal, field workflow or new product to phones. We design the core screens, connect your systems and help prepare both store submissions.",
        "What a mobile project includes", [
            ("Prototype", "Walk through a key task on a phone before committing to a build. Review navigation, text size and accessibility."),
            ("App and API development", "Connect sign-in, data and notifications. Plan for lost connections, denied permissions and safe retries."),
            ("Testing and launch", "Check devices, screen readers and upgrades. Prepare App Store and Google Play submissions and plan post-launch fixes.")],
        [("Discuss a mobile app", "/contact?type=package&pkg=mobile"), ("All services", "/services")], active="/services")

feature("ai-assurance", "Independent review", "Can your AI assistant be trusted to act?",
        "We test what your assistant says and does against your policies. You get examples of failures, their impact and a recommendation on what to fix before release.",
        "What you receive", [
            ("A test set you can reuse", "We turn representative tasks, missing information and policy exceptions into scenarios with agreed expected outcomes."),
            ("A record of failures", "Review unsupported answers, missed escalations and actions taken without approval. See the input and evidence behind each finding."),
            ("A release recommendation", "Separate launch blockers from smaller issues. Rerun the same scenarios when the model, prompts or integrations change.")],
        [("Request a review", "/contact?type=package&pkg=ai-assurance"), ("See an example", "/insights")], active="/services")

feature("government", "Government contracting", "Support for agencies and prime contractors",
        "Bring NoorSync into a proposal or delivery team for program support, staffing, cloud migration, software modernization and independent testing.",
        "Ways to team with us", [
            ("Proposal support", "Share a public solicitation and response deadline. We can help scope the technical work and define acceptance criteria."),
            ("Subcontract delivery", "Assign a web or mobile workflow, API integration or automated regression suite with clear handoff requirements."),
            ("Independent verification", "Request Section 508 testing, a review of AI outputs or a release report with findings linked to requirements.")],
        [("Discuss teaming", "/contact?type=teaming"), ("Company identifiers", "/work-with-us#company")],
        '<p class="demo-wrap">For an agency inquiry, <a href="/contact?type=government">share the opportunity and due date</a>. Please send public information only.</p>')

feature("industries", "Industries", "Where our engineering services fit",
        "Explore sample projects for healthcare, government and software teams. Each starts with a workflow and a specific way to measure improvement.",
        "Example projects", [
            ("Healthcare and insurance", "Test an eligibility portal with synthetic records. Check that the explanation matches the coverage rule and that exceptions reach a reviewer."),
            ("Public sector", "Modernize a form so residents can submit it by phone or keyboard. Verify that errors are announced and each submission gets one receipt."),
            ("Software and SaaS", "Evaluate a support assistant against past questions with identifying details removed. Measure unsupported answers and missed handoffs.")],
        [("Government contracting", "/government"), ("Explore services", "/services")])

feature("insights", "Engineering insights · AI evaluation", "How to test an AI reminder",
        "A coach can write a perfect message and still interrupt someone at the wrong time. Check the delivery decision separately from the wording.",
        "Three tests before release", [
            ("Complete the task just in time", "Queue a reminder for 8 pm. Check off the habit at 7:59. Expect zero notifications, even if the message was already drafted."),
            ("Cross midnight", "Set quiet hours from 10 pm to 7 am. Try 11 pm and 6 am in the user’s time zone. Both should be silent."),
            ("Retry delivery", "Simulate losing the delivery confirmation. Retry the same job and check that the device receives only one notification.")],
        [("Explore AI assurance", "/ai-assurance"), ("Read about Habitics", "/work")],
        '<div class="panel demo-wrap"><h3>Record the outcome</h3><p>For each test, save the expected action, local time, task state and actual delivery count. Repeat after a model or scheduler change. Report any unwanted sends separately so a strong writing score cannot hide them.</p></div>')

PAGES = [
    *EXTRA_PAGES,
    ("index.html", "/", "NoorSync | Technology Consulting, Engineering and IT Staffing", "Technology services for business and government. Explore consulting, software and mobile development, cloud, data, AI, quality, security and IT staffing.", HOME, "/"),
    ("services.html", "/services", "Services | NoorSync", "Consulting, web and mobile engineering, cloud operations, data integration, AI automation, testing, security and staffing.", CAPS, "/services"),
    ("work-with-us.html", "/work-with-us", "Work With Us | NoorSync", "Project, retainer, staff augmentation, subcontracting, and teaming engagements with NoorSync LLC for commercial and government teams.", CONTRACT, "/work-with-us"),
    ("packages.html", "/packages", "Packages | NoorSync", "Explore mobile and web app launches, AI pilots, assurance reviews and ongoing support.", PACKAGES, "/packages"),
    ("about.html", "/about", "About | NoorSync", "Technology consulting, engineering and staffing. NoorSync's mission, values, team, and delivery approach.", ABOUT, "/about"),
    ("contact.html", "/contact", "Contact | NoorSync", "Contact NoorSync LLC about a QA project, RFP, RFQ, subcontracting, staff augmentation, or teaming opportunity.", CONTACT, "/contact"),
    ("privacy.html", "/privacy", "Privacy Policy | NoorSync", "NoorSync LLC privacy policy.", PRIVACY, None),
    ("terms.html", "/terms", "Terms of Use | NoorSync", "NoorSync LLC terms of use.", TERMS, None),
    ("accessibility.html", "/accessibility", "Accessibility | NoorSync", "NoorSync LLC accessibility statement.", A11Y, None),
    ("404.html", "/404", "Page not found | NoorSync", "Page not found.", NOTFOUND, None),
]

for fn, path, title, desc, body, active in PAGES:
    (ROOT / fn).write_text(page(path, title, desc, body, active), encoding="utf-8")

for old, new in [("capabilities.html", "/services"), ("government-contracting.html", "/government")]:
    (ROOT / old).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Redirecting to NoorSync</title>
<link rel="canonical" href="{SITE}{new}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={new}">
<script>location.replace("{new}" + location.hash)</script></head><body><a href="{new}">Continue to {new}</a></body></html>''')
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}{'' if p == '/' else p}</loc></url>\n" for _, p, *_ in PAGES if p != "/404") + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(ROOT / "CNAME").write_text("noorsync.com\n")
print("built", len(PAGES), "pages")
