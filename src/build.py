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

NAV = [("/", "Home"), ("/services", "Services"), ("/products", "Products"),
       ("/packages", "Packages"), ("/work-with-us", "Work With Us"), ("/about", "About")]

PILLARS = [
    ("consulting", "Consulting and Strategy", "plan",
     "Make technology decisions with clarity. We help assess current systems, set priorities, and build practical roadmaps for AI, software, and IT.",
     ["IT strategy and roadmaps", "Digital transformation planning", "AI readiness assessments", "Solution and enterprise architecture", "Project and program management"]),
    ("engineering", "AI and Software Engineering", "spark",
     "Build what your organization needs: AI features, web and mobile applications, APIs, and integrations, with testing and security practices included.",
     ["AI assistants, automation, and agents", "Web and mobile app development", "Legacy modernization", "APIs and system integrations", "Data platforms and dashboards"]),
    ("cloud", "Cloud and Managed IT", "cloud",
     "Keep systems running. We help plan cloud migrations, set up DevOps pipelines, and support day-to-day IT operations, directly or with vetted partners.",
     ["Cloud migration and architecture", "DevOps and CI/CD", "Infrastructure setup and monitoring", "Microsoft 365 and Google Workspace administration", "Help desk and IT support"]),
    ("security", "Cybersecurity and Quality", "shield",
     "Reduce risk before release. We test software and assess security so your team can find and fix issues earlier.",
     ["Security and vulnerability assessments", "Test strategy and automation", "Performance and reliability testing", "Accessibility testing", "Compliance readiness support"]),
    ("talent", "IT Talent and Staffing", "team",
     "Add capacity when you need it: experienced IT professionals who join your team, and delivery leadership that keeps work organized.",
     ["IT staff augmentation", "Dedicated delivery teams", "Fractional technology leadership", "Agile delivery support", "Subcontracting and teaming"]),
]
SERVICES = [(p[1], p[3], p[2]) for p in PILLARS]
SERVICE_OPTIONS = ["IT strategy and consulting", "AI solutions", "Web or mobile app development", "Modernization and integrations", "Cloud and DevOps",
                   "Managed IT and help desk", "Cybersecurity assessment", "Testing and quality assurance", "Staff augmentation", "Project or program management"]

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
    "cloud": '<path d="M7 18.5a4.5 4.5 0 01-.7-8.95A6 6 0 0117.8 8.6 4.6 4.6 0 0117.5 18.5z"/>',
    "box": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/>',
    "ops": '<rect x="3" y="5" width="18" height="15" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
}

# ---------------------------------------------------------------- PRODUCTS
# To add a product: append a dict to PRODUCTS, rebuild, commit, push.
# platforms: (name, label). Say "on the App Store" / "on Google Play" only once the app is publicly live there.
HABITICS_ICON = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="11" fill="#2E9C6C"/>'
                 '<path d="M13 25.5l7 7L35 16.5M28 16h7.5v7.5" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>')
PRODUCTS = [
    dict(slug="habitics", name="Habitics", icon=HABITICS_ICON, color="#5FD3A0", category="Productivity and wellness",
         tagline="Build habits that stick, with an AI coach.",
         desc="Habitics turns your goals into small daily habits, reminds you at the right moment, and helps you stay on track.",
         features=["Describe a goal in plain words; AI suggests a few small daily habits", "Reminders tied to your goals, sent when a habit is still open", "Check-ins, streaks, and history"],
         platforms=[("Web", "Web app"), ("iPhone", "iOS app"), ("Android", "Android app")],
         url="https://habitics.com", cta="Visit habitics.com",
         note="Habitics is a wellness and productivity tool and does not provide medical advice.",
         preview=True),
]

def icon(name):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

LOGO = ('<svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true">'
        '<circle cx="20" cy="20" r="17" fill="none" stroke="currentColor" stroke-width="3"/>'
        '<path d="M12.5 20.5l5.5 5.5 11-12" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def e(s):
    return html.escape(s, quote=True)

def ul(items, cls="checks"):
    return f'<ul class="{cls}">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def steps(rows):
    return '<ol class="steps">' + "".join(f'<li><span class="num">{i:02d}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(rows, 1)) + "</ol>"

def cta_band(title="Ready to Discuss Your Requirement?",
             text="Tell us about your IT, AI, software, cloud, security, or staffing need, or a subcontracting or teaming opportunity."):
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
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"ProfessionalService","name":"NoorSync LLC","url":"{SITE}","email":"{EMAIL}","address":{{"@type":"PostalAddress","addressLocality":"Sacramento","addressRegion":"CA","addressCountry":"US"}},"description":"Full-service technology company providing consulting, AI and software engineering, cloud and managed IT, cybersecurity and quality, and IT talent, and building its own software products."}}</script>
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
      <p class="muted"><strong style="color:var(--text)">Technology, end to end.</strong><br>Consulting · Engineering · Talent · Products</p>
      <ul class="contact-list">
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li>Remote-first, worldwide</li>
      </ul>
    </div>
    <div><h3>Services</h3><ul>{caps}</ul></div>
    <div><h3>Engagement models</h3><ul><li>Fixed-scope projects</li><li>Ongoing retainers</li><li>Fractional leadership</li><li>Staff augmentation</li><li>Subcontracting</li><li>Prime-contractor teaming</li></ul></div>
    <div><h3>Company</h3><ul><li><a href="/">Home</a></li><li><a href="/services">Services</a></li><li><a href="/products">Products</a></li><li><a href="/packages">Packages</a></li><li><a href="/work-with-us">Work With Us</a></li><li><a href="/about">About</a></li><li><a href="/contact">Contact</a></li></ul></div>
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
pillar_cards += f'''<a class="pillar pillar-products reveal" href="/products">{icon("box")}<h3>Our Products</h3><p>We design, build, and operate our own software products, including Habitics, an AI-powered habit coach.</p>{ul(["Habitics for web, iPhone, and Android", "Built and run on our own platform", "New products in development"])}<span class="link-arrow">See products</span></a>'''

def platform_badges(p):
    return '<ul class="plat">' + "".join(f'<li class="{"soon" if st.lower().startswith(("coming", "planned")) else "on"}"><strong>{e(n)}</strong><span>{e(st)}</span></li>' for n, st in p["platforms"]) + '</ul>'

def habitics_preview():
    rows = [("Walk 8,000 steps", True, "6"), ("In bed by 10:30 pm", True, "3"), ("Read 20 pages", False, "")]
    li = "".join(f'<li class="{"done" if d else ""}"><span class="tick"></span>{e(t)}<em>{("🔥 " + n) if n else ""}</em></li>' for t, d, n in rows)
    return f'''<figure class="app-preview" aria-hidden="true"><div class="ap-card"><small>Today</small><strong>2 of 3 done</strong><div class="ap-bar"><span></span></div><ul>{li}</ul><p class="ap-coach">Coach: 20 pages before bed closes your day.</p></div><figcaption>Illustrative preview</figcaption></figure>'''

def product_row(p, featured=False):
    return f'''<article class="product reveal" id="{p["slug"]}" style="--pc:{p["color"]}">
  <div class="product-info">
    <div class="product-id">{p["icon"]}<div><h3>{e(p["name"])}</h3><p class="product-cat">{e(p["category"])}</p></div></div>
    <p class="product-tag">{e(p["tagline"])}</p>
    <p class="muted">{e(p["desc"])}</p>
    {ul(p["features"])}
    {platform_badges(p)}
    <div class="btn-row"><a class="btn btn-product" href="{p["url"]}" target="_blank" rel="noopener">{e(p["cta"])}<span class="sr-only"> (opens in a new tab)</span></a>{"" if featured else ""}</div>
    <p class="fine">{e(p["note"])}</p>
  </div>
  {habitics_preview() if p.get("preview") else ""}
</article>'''

PIPE = [("Discover", "Goals, risks, requirements"), ("Design", "Architecture and AI approach"), ("Build", "Software, data, and AI"),
        ("Verify", "Tests, evals, accessibility"), ("Secure", "Vulnerability and guardrails"), ("Launch", "Release with confidence"), ("Maintain", "Support and continuous improvement")]
pipe_html = "".join(f'<li style="--i:{i}"><span class="dot"></span><div><strong>{e(a)}</strong><small>{e(b)}</small></div><span class="ok" aria-hidden="true">✓</span></li>' for i, (a, b) in enumerate(PIPE))

HOME = f'''
<section class="hero">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="badge"><span class="pulse"></span>Consulting · Engineering · Talent · Products</p>
      <h1>Technology, <span class="grad">end&nbsp;to&nbsp;end.</span></h1>
      <p class="lead">NoorSync is a full-service technology company. We help businesses and public-sector organizations plan, build, run, and secure their technology, and we build and operate software products of our own.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="/contact">Start a Project</a>
        <a class="btn btn-ghost" href="/services">Explore Services</a>
      </div>
      <ul class="trust-row" aria-label="Company facts">
        <li>Commercial and public sector</li><li>SAM.gov registered</li><li>Global delivery</li><li>Our own software products</li>
      </ul>
    </div>
    <div class="hero-visual" aria-hidden="true">
      <div class="console">
        <div class="console-bar"><span></span><span></span><span></span><em>noorsync / delivery-pipeline</em></div>
        <ol class="pipe">{pipe_html}</ol>
        <div class="console-foot"><span class="pulse"></span>Planned, built, verified, and supported.</div>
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
      <video id="intro-video" controls playsinline preload="metadata" poster="/assets/video/poster.jpg?v={ver('assets/video/poster.jpg')}" aria-label="NoorSync introduction video">
        <source src="/assets/video/noorsync-intro.mp4?v={ver('assets/video/noorsync-intro.mp4')}" type="video/mp4">
        <track kind="captions" src="/assets/video/noorsync-intro.vtt?v={ver('assets/video/noorsync-intro.vtt')}" srclang="en" label="English" default>
        Your browser does not support video. <a href="/assets/video/noorsync-intro.mp4">Download the video</a>.
      </video>
    </div>
    <div class="chapters" role="group" aria-label="Jump to a chapter"><button type="button" class="chap" data-t="0">Intro</button><button type="button" class="chap" data-t="8.8">Who we are</button><button type="button" class="chap" data-t="13.83">Consulting</button><button type="button" class="chap" data-t="17.91">AI &amp; Apps</button><button type="button" class="chap" data-t="21.66">Cloud &amp; IT</button><button type="button" class="chap" data-t="25.53">Cybersecurity</button><button type="button" class="chap" data-t="30.26">Talent</button><button type="button" class="chap" data-t="34.21">Products</button><button type="button" class="chap" data-t="38.8">How we deliver</button><button type="button" class="chap" data-t="47.22">Get started</button></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">What we do</p>
      <h2>Full-service IT and AI, from one partner</h2>
      <p class="muted">Consulting, engineering, operations, security, and talent, delivered by experienced specialists and, where needed, vetted partners.</p>
    </div>
    <div class="pillar-grid">{pillar_cards}</div>
    <div class="pkg-banner reveal"><div><strong>Clear packages for every stage.</strong> <span class="muted">From an AI pilot or software launch to dedicated teams, managed IT, and ongoing maintenance.</span></div><a class="btn btn-ghost" href="/packages">See packages</a></div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Our products</p>
      <h2>Products we build and run</h2>
      <p class="muted">We apply the same engineering, security, and support practices to our own products that we bring to client work.</p>
    </div>
    {product_row(PRODUCTS[0])}
    <p><a class="link-arrow" href="/products">All products</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="reveal">
      <p class="eyebrow">Why NoorSync</p>
      <h2>Capable. Reliable. Responsible.</h2>
      <p class="muted">One partner across strategy, engineering, operations, security, and talent, with structured delivery and clear accountability on every engagement.</p>
      <a class="link-arrow" href="/about">How we work</a>
    </div>
    <div class="feature-grid reveal">
      <div><h3>Capable</h3><p>Consulting, engineering, cloud, security, and talent under one roof, plus products we build and run ourselves.</p></div>
      <div><h3>Reliable</h3><p>Clear scope, a named lead, regular status, and documented results leadership can review.</p></div>
      <div><h3>Responsible</h3><p>Security, privacy, and quality practices built into how we work, and honest communication throughout.</p></div>
      <div><h3>Flexible</h3><p>Fixed projects, managed services, embedded specialists, or subcontracts.</p></div>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <div class="section-head">
      <p class="eyebrow">Industries</p>
      <h2>Industries we serve</h2>
      <p class="muted">We work across sectors, applying engineering, testing, and security practices suited to regulated and high-stakes environments.</p>
    </div>
    <div class="pill-grid">{"".join(f"<span>{e(x)}</span>" for x in ["Healthcare and insurance", "Financial services and fintech", "SaaS and technology", "Government and public sector", "Utilities and energy", "E-commerce and retail", "Education and nonprofits", "Public safety"])}</div>
  </div>
</section>

{cta_band("Have a project in mind?", "Tell us what you want to plan, build, run, or secure. We aim to reply within one business day.")}
'''

# ---------------------------------------------------------------- CAPABILITIES
TOOLKIT = [
    ("Languages", "Python, Java, JavaScript, TypeScript, SQL, Bash"),
    ("Application development", "React, Next.js, Node.js, Python (FastAPI, Django), Java (Spring Boot), REST and GraphQL APIs"),
    ("Mobile development", "iOS, Android, cross-platform frameworks"),
    ("AI and machine learning", "OpenAI, Claude, Azure OpenAI, LangChain, LlamaIndex, vector databases, embeddings, RAG"),
    ("AI evaluation and safety", "DeepEval, RAGAS, TruLens, Giskard, PromptFoo, LangSmith / LangFuse, OpenAI Evals"),
    ("Cloud and infrastructure", "AWS, Microsoft Azure, Docker, Kubernetes, Terraform, serverless"),
    ("IT operations", "Microsoft 365, Google Workspace, Entra ID, endpoint management, ticketing"),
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
    <h1>Full-service IT and AI, end to end</h1>
    <p class="lead">Consulting, AI and software engineering, cloud and managed IT, cybersecurity and quality, and IT talent from one accountable partner, delivered by NoorSync and, where needed, vetted partners.</p>
    <nav class="toc" aria-label="On this page">
      <a href="#consulting">Consulting</a><a href="#engineering">AI &amp; Software</a><a href="#cloud">Cloud &amp; Managed IT</a><a href="#security">Cybersecurity &amp; Quality</a><a href="#talent">IT Talent</a><a href="#toolkit">Technology</a>
    </nav>
  </div>
</section>

<section class="section" id="consulting">
  <div class="wrap split">
    <div>{icon("plan")}<p class="eyebrow">Consulting and Strategy</p><h2>Clear plans for technology decisions</h2><p class="muted">We review where you are today, agree on priorities, and lay out a practical plan your leadership can act on.</p>{ul(['IT strategy and technology roadmaps', 'Digital transformation planning', 'AI readiness and use-case assessments', 'Solution and enterprise architecture', 'Project and program management (PMO)', 'Vendor and tool evaluation'])}</div>
    <div><div class="panel roadmap"><p class="eyebrow">A typical roadmap</p>{steps([("Assess", "Current systems, costs, risks, and goals."), ("Prioritize", "Initiatives ranked by value, effort, and risk."), ("Plan", "Phased roadmap, budget ranges, and owners."), ("Deliver", "Program management through execution.")])}</div></div>
  </div>
</section>
<section class="section alt" id="engineering">
  <div class="wrap split">
    <div>{icon("spark")}<p class="eyebrow">AI and Software Engineering</p><h2>AI and software, built for real use</h2><p class="muted">We design and build AI features, web and mobile applications, and integrations, with testing and security practices included in the work.</p>{ul(['AI assistants and knowledge search (RAG)', 'Workflow automation and AI agents', 'Web applications and customer portals', 'iOS and Android mobile apps', 'Legacy modernization', 'APIs and system integrations'])}</div>
    <div><figure class="loop-fig"><video class="loop" src="/assets/video/ai-solutions.mp4" poster="/assets/video/ai-solutions.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">An AI assistant summarizing support tickets with cited sources</figcaption></figure></div>
  </div>
</section>
<section class="section" id="cloud">
  <div class="wrap split">
    <div>{icon("cloud")}<p class="eyebrow">Cloud and Managed IT</p><h2>Reliable cloud and everyday IT</h2><p class="muted">We help move and run systems in the cloud and support daily IT operations. Some services may be delivered with vetted partners; we identify them in each proposal.</p>{ul(['Cloud migration and architecture', 'DevOps and CI/CD pipelines', 'Infrastructure setup and monitoring', 'Microsoft 365 and Google Workspace administration', 'Help desk and end-user support', 'Backup and recovery planning'])}</div>
    <div><figure class="loop-fig"><video class="loop" src="/assets/video/software-engineering.mp4" poster="/assets/video/software-engineering.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">Code being written and deployed to the cloud</figcaption></figure></div>
  </div>
</section>
<section class="section alt" id="security">
  <div class="wrap split">
    <div>{icon("shield")}<p class="eyebrow">Cybersecurity and Quality</p><h2>Find issues before your users do</h2><p class="muted">We test functionality, performance, accessibility, and security, and report clear findings with recommended fixes.</p>{ul(['Security and vulnerability assessments', 'Test strategy and independent verification (IV&V)', 'UI, API, and data test automation', 'Performance and reliability testing', 'Accessibility testing', 'Compliance readiness support'])}</div>
    <div><figure class="loop-fig"><video class="loop" src="/assets/video/assurance.mp4" poster="/assets/video/assurance.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">Automated tests passing a release quality gate</figcaption></figure></div>
  </div>
</section>
<section class="section" id="talent">
  <div class="wrap split">
    <div>{icon("team")}<p class="eyebrow">IT Talent and Staffing</p><h2>Experienced people, organized delivery</h2><p class="muted">Skilled IT professionals who join your team when you need capacity, and delivery leadership that keeps work organized and visible.</p>{ul(['IT staff augmentation', 'Dedicated delivery teams', 'Fractional technology and AI leadership', 'Project and program management', 'Agile delivery and change management', 'Ongoing maintenance and support'])}</div>
    <div><figure class="loop-fig"><video class="loop" src="/assets/video/talent.mp4" poster="/assets/video/talent.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video><figcaption class="sr-only">Project tasks moving across a delivery board</figcaption></figure></div>
  </div>
</section>

<section class="section alt" id="toolkit">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Technology</p><h2>Technology we work with</h2><p class="muted">We adapt to the stack your team already uses.</p></div>
    <div class="toolkit">{toolkit_html}</div>
    <p class="fine disclaimer">Service scope, staffing, and delivery approach are confirmed in each written proposal. Testing and security assessments reduce risk but cannot guarantee that software or systems are free of defects or vulnerabilities. Compliance readiness support is not legal advice or certification. Product and tool names are trademarks of their respective owners, listed only to describe technologies we work with; no affiliation or endorsement is implied.</p>
  </div>
</section>
{cta_band("Ready to get started?", "Tell us about your strategy, software, cloud, security, or staffing need. We aim to reply within one business day.")}
'''

# ---------------------------------------------------------------- CONTRACTING
COMMERCIAL = [("Project-based delivery", "Defined-scope delivery of a strategy, AI, software, cloud, or security initiative, with one accountable NoorSync lead."),
              ("Staff augmentation", "Experienced engineers, AI specialists, IT support, QA, analysts, and project managers embedded in your team."),
              ("Retainer and managed services", "Ongoing engineering, managed IT, security, and maintenance support, scaled to your needs."),
              ("Assessment and advisory", "IT, AI, architecture, security, or delivery assessments with a written roadmap.")]
GOV = [("Subcontracting", "Subcontracting support for prime contractors on government technology and modernization programs."),
       ("Teaming", "Teaming with primes pursuing AI, software, cloud, cybersecurity, and IT services work."),
       ("Task orders", "RFQ and task order responses for application development, AI, IT services, independent verification, and PMO work."),
       ("Staff augmentation", "Senior technical and program personnel to strengthen government program teams.")]
FACTS = [("Legal name", "NoorSync LLC"), ("Entity type", "Limited Liability Company (California, USA)"),
         ("UEI", "QWFADGY7HNV8"), ("CAGE code", "248H6"), ("SAM.gov", "Registered"),
         ("NAICS", "541511, 541512, 541513, 541519, 541611"), ("PSC", "DA01"),
         ("Service area", "Remote-first, worldwide"), ("Products", "Habitics"), ("Email", EMAIL), ("Website", "noorsync.com")]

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
    <div class="section-head"><p class="eyebrow">Government contracting</p><h2>Support for agencies and prime contractors</h2><p class="muted">NoorSync offers federal, state, and local agencies and prime contractors support in AI, software engineering, IT services, cybersecurity, independent verification, and program management.</p></div>
    <div class="grid-4">{cards(GOV)}</div>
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
      <p class="muted">One page with our core competencies and company data, including UEI, CAGE, and NAICS codes.</p>
      <div class="btn-row"><a class="btn btn-primary" href="/assets/NoorSync-Capability-Statement.pdf?v={ver('assets/NoorSync-Capability-Statement.pdf')}" download>Download PDF</a><a class="btn btn-ghost" href="/contact?type=capability">Ask a question</a></div>
    </div>
  </div>
</section>
{cta_band("Ready to discuss an opportunity?", "Contact NoorSync LLC about an RFP, RFQ, subcontracting opportunity, or teaming requirement.")}
'''

# ---------------------------------------------------------------- ABOUT
VALUES = [("Integrity", "We describe our qualifications, capacity, and results accurately."), ("Excellence", "We hold our work to high engineering, testing, and security standards."),
          ("Accountability", "We communicate clearly and take ownership of our commitments."), ("Partnership", "We work as one team with clients and partners.")]
STEPS = [("Understand the requirement", "Review business goals, technical scope, risks, delivery constraints, and acceptance criteria."),
         ("Design the solution", "Agree on architecture, AI approach, delivery plan, responsibilities, and quality gates."),
         ("Build and verify", "Deliver in short iterations, with testing, security, and evaluation as part of each increment."),
         ("Launch with evidence", "Release with documented results, known risks, and readiness information for leadership sign-off."),
         ("Maintain and improve", "Support, monitor, and improve the system, and transfer knowledge to your team.")]


ABOUT = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">About NoorSync</p>
    <h1>A technology partner built on trust</h1>
    <p class="lead">NoorSync is a full-service technology company. We deliver consulting, engineering, cloud, security, and talent to organizations, and we build and operate our own software products, with a focus on capability, reliability, and responsibility.</p>
  </div>
</section>
<section class="section">
  <div class="wrap split">
    <div><p class="eyebrow">Who we are</p><h2>Services and products under one roof</h2>
      <p class="muted">We help organizations plan, build, run, and secure technology through consulting, AI and software engineering, cloud and managed IT, cybersecurity and quality, and IT talent.</p>
      <p class="muted">We also build and operate our own <a href="/products">software products</a>, including Habitics, an AI-powered habit coach for web, iPhone, and Android, with new products in development.</p>
      <p class="muted">NoorSync is available for direct engagements, staff augmentation, subcontracting under prime contractors, and teaming on larger opportunities.</p></div>
    <div class="stack">
      <div class="panel"><p class="eyebrow">Our mission</p><p>Help organizations plan, build, run, and secure technology they can rely on, through disciplined engineering, clear communication, and accountable execution.</p></div>
      <div class="panel"><p class="eyebrow">Our vision</p><p>Grow into a global technology company: a full-service IT and AI partner for organizations, and a maker of software products people use every day.</p></div>
    </div>
  </div>
</section>
<section class="section name-section" id="the-name">
  <div class="wrap split">
    <div class="reveal"><p class="eyebrow">The name</p><h2>Bringing light to technology</h2>
      <p class="muted"><strong style="color:var(--text)">Noor</strong> means <em>light</em>. It stands for clarity, energy, and speed: shedding light on complex problems, finding the clear path forward, and moving with purpose.</p>
      <p class="muted"><strong style="color:var(--text)">Sync</strong> means bringing things together: aligning people, systems, and goals so everything works as one.</p>
      <p class="muted"><strong style="color:var(--text)">NoorSync</strong> is our purpose in a word: to bring clarity and momentum to every organization, system, and product we work with, and keep it all in sync.</p></div>
    <div class="name-art reveal" aria-hidden="true">
      <div class="name-word"><span class="nw-noor">Noor</span><span class="nw-sync grad">Sync</span></div>
      <div class="name-defs"><div><b>Noor</b><span>light · clarity · energy</span></div><div><b class="grad">Sync</b><span>together · aligned · as one</span></div></div>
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
    <div><p class="eyebrow">Our team</p><h2>The right people for each engagement</h2>
      <p class="muted">NoorSync assembles experienced engineers, AI specialists, IT and security professionals, and project managers, including employees, contractors, and vetted partners, around each client's goals.</p>
      <p class="muted">Senior people stay involved from scoping through delivery, so you have direct access to decision-makers.</p></div>
    <div class="panel"><p class="eyebrow">Example engagements</p>
      {ul(["IT strategy, AI readiness, and technology roadmaps", "Web and mobile applications, portals, and MVPs", "Cloud migration, DevOps, and managed IT support", "Security assessments and independent testing", "IT staff augmentation, PMO, and Agile delivery", "Ongoing support, maintenance, and improvement"])}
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
    ("spark", "AI Readiness Assessment", "Typically 2 weeks", "Find where AI pays off and how to adopt it safely.",
     ["Prioritized AI use cases", "Data and risk review", "90-day roadmap"], "ai-readiness"),
    ("spark", "AI Assistant Pilot", "Typically 4 to 6 weeks", "A working AI assistant on your own data.",
     ["Built on your documents (RAG)", "Accuracy and safety evaluation", "Guardrails and handoff"], "ai-pilot"),
    ("code", "Software Launch", "Typically 8 to 12 weeks", "Design, build, and launch a web or mobile app or MVP.",
     ["Product design and architecture", "Build, test, and deploy", "Launch support"], "software-launch"),
    ("shield", "Quality & Security Audit", "Typically 2 to 3 weeks", "Find where your software is most at risk.",
     ["Quality and security review", "Pilot test automation", "Prioritized fix plan"], "qa-audit"),
]
PKG_ONGOING = [
    ("team", "Dedicated Team", "Monthly", "Engineers, AI specialists, QA, and PMs embedded in your team.",
     ["Scale up or down monthly", "Your tools and processes", "One accountable lead"], "dedicated-team"),
    ("cloud", "Managed IT & Cloud", "Monthly", "Day-to-day support for your cloud, accounts, and users.",
     ["Cloud and account administration", "Monitoring and updates", "Help desk support"], "managed-it"),
    ("ops", "Care & Maintenance", "Monthly", "Keep your software and AI current, patched, and improving.",
     ["Monitoring and updates", "Security patches", "Ongoing improvements"], "care-maintenance"),
]
def pkg_card(ic, t, dur, d, items, slug):
    return f'''<article class="pkg reveal">{icon(ic)}<p class="pkg-tag">{e(dur)}</p><h3>{e(t)}</h3><p class="muted">{e(d)}</p>{ul(items)}<a class="btn btn-ghost" href="/contact?type=package&amp;pkg={slug}">Request</a></article>'''
PACKAGES = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Packages</p>
    <h1>Clear packages for every stage</h1>
    <p class="lead">Start with a defined project, or bring us in as an ongoing partner. Each package is scoped and quoted after a no-cost 30-minute discovery call.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Projects · Fixed price once scoped</p><h2>Launch something specific</h2></div>
    <div class="pkg-grid four">{"".join(pkg_card(*x) for x in PKG_PROJECTS)}</div>
  </div>
</section>
<section class="section alt">
  <div class="wrap">
    <div class="section-head"><p class="eyebrow">Partnerships · Monthly</p><h2>Keep the momentum going</h2></div>
    <div class="pkg-grid">{"".join(pkg_card(*x) for x in PKG_ONGOING)}</div>
    <p class="fine disclaimer">Durations are typical estimates. Final scope, deliverables, timeline, price, and terms are set only in a signed written agreement.</p>
  </div>
</section>
{cta_band("Not sure where to start?", "Book a no-cost 30-minute discovery call and we will recommend the right package.")}
'''

# ---------------------------------------------------------------- CONTACT
OPP = [("package", "Starter package"), ("product", "Product inquiry"), ("commercial", "Commercial project"), ("government", "Government opportunity"), ("teaming", "Prime contractor teaming"),
       ("subcontracting", "Subcontracting"), ("staffaug", "Staff augmentation"), ("capability", "Capability statement request"), ("general", "General inquiry")]
FAQ = [("What types of engagements does NoorSync support?", "Fixed-scope projects, ongoing retainers and managed services, fractional leadership, staff augmentation, assessments, subcontracting, and prime-contractor teaming."),
       ("Is NoorSync available for government contracting?", "Yes. NoorSync is registered in SAM.gov and supports federal, state, and local agencies and prime contractors through subcontracting, teaming, task order responses, and staff augmentation."),
       ("How quickly can NoorSync begin an engagement?", "We aim to respond to inquiries within one business day. Start dates depend on scope, staffing, and agreed terms."),
       ("Where does NoorSync work?", "NoorSync is remote-first and works with clients across regions and time zones, and on site when an engagement requires it and it is agreed in writing."),
       ("Does NoorSync build its own products?", "Yes. NoorSync builds and operates its own software, including Habitics, an AI-powered habit coach for web, iPhone, and Android. See the Products page."),
       ("Where can I get your capability statement?", "Download it from the Work With Us page, or email hello@noorsync.com.")]
svc_checks = "".join(f'<label class="check"><input type="checkbox" name="services" value="{e(x)}"><span>{e(x)}</span></label>' for x in SERVICE_OPTIONS)

CONTACT = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Contact</p>
    <h1>Let's discuss your requirement</h1>
    <p class="lead">Tell us about your IT plan, AI idea, software or app project, cloud or security need, staffing gap, RFP, or teaming opportunity.</p>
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
          <li>Remote-first, worldwide</li>
        </ul>
      </div>
      <div class="panel">
        <p class="eyebrow">What happens next</p>
        {steps([("Submit your inquiry", "Your details, opportunity type, and a short description."), ("Initial review", "We aim to confirm receipt within one business day."), ("Discovery call", "A brief call on scope, timeline, and requirements."), ("Proposal or next steps", "A written response, capability statement, or proposal.")])}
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

# ---------------------------------------------------------------- PRODUCTS PAGE
placeholder = '''<article class="product product-soon reveal"><div class="product-info"><div class="product-id"><span class="soon-ic">{0}</span><div><h3>Next products</h3><p class="product-cat">In development</p></div></div><p class="muted">Our product team is building the next NoorSync products. Interested in early access or a partnership?</p><div class="btn-row"><a class="btn btn-ghost" href="/contact?type=product">Get in touch</a></div></div></article>'''.format(icon("box"))
PRODUCTS_PAGE = f'''
<section class="page-hero">
  <div class="wrap">
    <p class="eyebrow">Products</p>
    <h1>Software we build and own</h1>
    <p class="lead">Alongside client work, NoorSync designs, builds, and operates its own software products. Each product has its own website, terms, and privacy policy.</p>
  </div>
</section>
<section class="section">
  <div class="wrap product-list">
    {"".join(product_row(p) for p in PRODUCTS)}
    {placeholder if len(PRODUCTS) < 5 else ""}
    <p class="fine disclaimer">Product features, platforms, and availability may change. Apple, iPhone, and App Store are trademarks of Apple Inc., registered in the U.S. and other countries. Android and Google Play are trademarks of Google LLC. Previews are illustrative.</p>
  </div>
</section>
{cta_band("Want a product like this for your organization?", "We build web and mobile apps for clients with the same team and practices we use for our own products.")}
'''

# ---------------------------------------------------------------- LEGAL
def legal(title, paras):
    return f'''<section class="page-hero"><div class="wrap narrow"><p class="eyebrow">Legal</p><h1>{e(title)}</h1><p class="fine">Last updated {datetime.date.today():%B %Y}</p></div></section>
<section class="section"><div class="wrap narrow prose">{"".join(f"<h2>{e(h)}</h2><p>{p}</p>" for h, p in paras)}</div></section>'''

PRIVACY = legal("Privacy Policy", [
    ("Scope", "This policy covers the noorsync.com website. NoorSync products, such as Habitics, have their own privacy policies on their own websites."),
    ("Information we collect", "When you send an inquiry, we receive the details you enter, such as your name, organization, email, phone, and message. This site does not use advertising or tracking cookies."),
    ("Form delivery", "Contact form submissions are delivered to our inbox through Google Apps Script, run on NoorSync's own Google account. No third-party form service or advertising is involved."),
    ("How we use it", "We use your information only to respond to your inquiry and discuss a potential engagement. We do not sell your information or share it with third parties for their marketing."),
    ("Service providers", "This site is hosted on GitHub Pages and loads fonts from Google Fonts. These providers may receive technical data such as your IP address to deliver the site. See their privacy statements for details."),
    ("Children", "This site is intended for business audiences and is not directed to children under 13."),
    ("Your choices", f"To ask what we hold about you, or to have it corrected or deleted, email <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."),
    ("Changes", "We may update this policy. The date above shows the latest version."),
])
TERMS = legal("Terms of Use", [
    ("Use of this site", "This site provides general information about NoorSync LLC, its services, and its products. Content may change without notice."),
    ("No offer or contract", "Descriptions of services, packages, timelines, and products are general information, not an offer or a guarantee. Any engagement is governed only by a signed written agreement."),
    ("No professional advice", "Content on this site is general information and is not legal, financial, security, compliance, or medical advice."),
    ("Products", "NoorSync products, such as Habitics, are governed by their own terms of service and privacy policies, published on each product's website."),
    ("Intellectual property", "Site content and the NoorSync name and logo belong to NoorSync LLC. You may not copy or reuse them without permission, except as allowed by law."),
    ("Third-party names and links", "Third-party product, tool, and platform names (including Apple, iPhone, App Store, Android, and Google Play) are trademarks of their respective owners and are used only to identify those technologies; no affiliation or endorsement is implied. Links to other websites are provided for convenience, and NoorSync is not responsible for their content."),
    ("No warranty", "The site is provided as is and as available, without warranties of any kind, to the fullest extent permitted by law."),
    ("Limitation of liability", "To the fullest extent permitted by law, NoorSync LLC is not liable for any indirect, incidental, special, or consequential damages arising from your use of this site."),
    ("Changes", "We may update these terms. The date above shows the latest version."),
    ("Governing law", f"These terms are governed by the laws of the State of California. Questions: <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."),
])
A11Y = legal("Accessibility Statement", [
    ("Our commitment", "NoorSync aims for this site to conform to WCAG 2.2 Level AA. It uses semantic HTML, keyboard-accessible navigation, visible focus states, sufficient color contrast, and respects reduced-motion settings."),
    ("Feedback", f"If you run into a barrier, email <a href=\"mailto:{EMAIL}\">{EMAIL}</a> and we will respond within two business days."),
])
NOTFOUND = '''<section class="page-hero"><div class="wrap narrow center"><p class="eyebrow">404</p><h1>Page not found</h1><p class="lead">The page you are looking for doesn't exist or has moved.</p><div class="btn-row center"><a class="btn btn-primary" href="/">Go home</a><a class="btn btn-ghost" href="/contact">Contact us</a></div></div></section>'''

PAGES = [
    ("index.html", "/", "NoorSync | IT, AI, and Software Solutions", "NoorSync is a full-service technology company: consulting, AI and software engineering, cloud and managed IT, cybersecurity and quality, IT talent, and its own software products, including Habitics.", HOME, "/"),
    ("services.html", "/services", "Services | NoorSync", "Consulting and strategy, AI and software engineering, cloud and managed IT, cybersecurity and quality, and IT talent and staffing from NoorSync LLC.", CAPS, "/services"),
    ("products.html", "/products", "Products | NoorSync", "Software products built and operated by NoorSync LLC, including Habitics, an AI-assisted habit tracker.", PRODUCTS_PAGE, "/products"),
    ("work-with-us.html", "/work-with-us", "Work With Us | NoorSync", "Project, retainer, staff augmentation, subcontracting, and teaming engagements with NoorSync LLC for commercial and government teams.", CONTRACT, "/work-with-us"),
    ("packages.html", "/packages", "Packages | NoorSync", "NoorSync packages: AI Readiness Assessment, AI Assistant Pilot, Software Launch, Quality & Security Audit, Dedicated Team, Managed IT & Cloud, and Care & Maintenance.", PACKAGES, "/packages"),
    ("about.html", "/about", "About | NoorSync", "About NoorSync, a full-service technology company: mission, vision, values, team, and delivery approach.", ABOUT, "/about"),
    ("contact.html", "/contact", "Contact | NoorSync", "Contact NoorSync LLC about an IT, AI, software, cloud, security, or staffing need, an RFP or RFQ, subcontracting, or teaming.", CONTACT, "/contact"),
    ("privacy.html", "/privacy", "Privacy Policy | NoorSync", "NoorSync LLC privacy policy.", PRIVACY, None),
    ("terms.html", "/terms", "Terms of Use | NoorSync", "NoorSync LLC terms of use.", TERMS, None),
    ("accessibility.html", "/accessibility", "Accessibility | NoorSync", "NoorSync LLC accessibility statement.", A11Y, None),
    ("404.html", "/404", "Page not found | NoorSync", "Page not found.", NOTFOUND, None),
]

for fn, path, title, desc, body, active in PAGES:
    (ROOT / fn).write_text(page(path, title, desc, body, active), encoding="utf-8")

for old, new in [("capabilities.html", "/services"), ("government-contracting.html", "/work-with-us")]:
    (ROOT / old).write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Redirecting to NoorSync</title>
<link rel="canonical" href="{SITE}{new}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={new}">
<script>location.replace("{new}" + location.hash)</script></head><body><a href="{new}">Continue to {new}</a></body></html>''')
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}{'' if p == '/' else p}</loc></url>\n" for _, p, *_ in PAGES if p != "/404") + "</urlset>\n")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
(ROOT / "CNAME").write_text("noorsync.com\n")
print("built", len(PAGES), "pages")
