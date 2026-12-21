"""End-to-end tests for the NoorSync site (mirrors GitHub Pages URL handling)."""
import re, sys
from urllib.parse import urlparse, parse_qs, unquote, unquote_plus
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8766"
AXE = open("/tmp/node_modules/axe-core/axe.min.js").read()
PAGES = {
    "/": "Technology, end",
    "/services": "Full-service IT and AI, end to end",
    "/products": "Software we build and own",
    "/work-with-us": "Flexible ways to work together",
    "/about": "A technology partner built on trust",
    "/packages": "Clear packages for every stage",
    "/contact": "Let's discuss your requirement",
    "/privacy": "Privacy Policy",
    "/terms": "Terms of Use",
    "/accessibility": "Accessibility Statement",
}
results = []

def check(name, cond, detail=""):
    results.append((name, bool(cond), detail))

def block_external(route):
    host = urlparse(route.request.url).hostname
    route.continue_() if host in ("127.0.0.1", "localhost") else route.abort()

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(viewport={"width": 1280, "height": 900})
    ctx.route("**/*", block_external)
    pg = ctx.new_page()
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.on("console", lambda m: m.type == "error" and "net::ERR_FAILED" not in m.text and "404 (Not Found)" not in m.text and "500 (Internal" not in m.text and errors.append(m.text))

    internal_links = set()
    for path, h1 in PAGES.items():
        r = pg.goto(BASE + path)
        check(f"{path} loads 200", r.status == 200, r.status)
        check(f"{path} H1", h1.lower() in pg.locator("h1").inner_text().lower(), pg.locator("h1").inner_text())
        check(f"{path} single H1", pg.locator("h1").count() == 1)
        check(f"{path} title + meta description", pg.title() and pg.locator('meta[name=description]').get_attribute("content"))
        check(f"{path} canonical", (pg.locator("link[rel=canonical]").get_attribute("href") or "").startswith("https://noorsync.com"))
        check(f"{path} header + footer", pg.locator(".site-header").count() == 1 and pg.locator(".site-footer").count() == 1)
        if path in ("/", "/services", "/products", "/packages", "/work-with-us", "/about", "/contact"):
            cur = pg.locator('#nav a[aria-current="page"]')
            check(f"{path} nav marks current page", cur.count() == 1)
        for a in pg.locator("a[href]").all():
            href = a.get_attribute("href")
            if href.startswith("/"):
                internal_links.add(href)
        # images/icons, no horizontal overflow
        check(f"{path} no horizontal overflow (desktop)", pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
        # accessibility (axe, WCAG A/AA)
        pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))"); pg.wait_for_timeout(700)
        pg.add_script_tag(content=AXE)
        res = pg.evaluate("async () => (await axe.run(document, {runOnly:['wcag2a','wcag2aa','wcag21aa']})).violations.map(v => v.id + ' (' + v.nodes.length + ')')")
        check(f"{path} axe WCAG AA", not res, res)

    # every internal link and anchor resolves
    for href in sorted(internal_links):
        if href.startswith("/assets/"):
            check(f"link {href}", ctx.request.get(BASE + href).status == 200); continue
        url_path, _, frag = href.partition("#")
        url_path = url_path.split("?")[0] or "/"
        pg.goto("about:blank")
        r = pg.goto(BASE + href)
        ok = r is not None and r.status == 200
        if ok and frag:
            ok = pg.locator(f"#{frag}").count() == 1
        check(f"link {href}", ok, r and r.status)

    # assets
    for a in ["/assets/style.css", "/assets/main.js", "/assets/favicon.svg", "/robots.txt", "/sitemap.xml", "/CNAME"]:
        r = ctx.request.get(BASE + a)
        check(f"asset {a}", r.status == 200, r.status)
    check("CNAME is noorsync.com", ctx.request.get(BASE + "/CNAME").text().strip() == "noorsync.com")

    # 404
    r = pg.goto(BASE + "/does-not-exist")
    check("404 status", r.status == 404, r.status)
    check("404 page content", "Page not found" in pg.locator("h1").inner_text())

    # contact links
    pg.goto(BASE + "/")
    check("mailto link", pg.locator('a[href="mailto:hello@noorsync.com"]').count() >= 1)
    check("no phone number on site", pg.locator('a[href^="tel:"]').count() == 0 and '650' not in pg.content())

    # CTA navigation from home
    pg.goto(BASE + "/")
    pg.get_by_role("link", name="Start a Project").first.click()
    pg.wait_for_load_state()
    check("Home CTA -> /contact", pg.url.rstrip("/").endswith("/contact"), pg.url)

    # contact form: validation
    pg.goto(BASE + "/contact")
    pg.get_by_role("button", name="Send Inquiry").click()
    check("empty form shows error", "required" in pg.locator(".form-status").inner_text().lower())
    check("empty form focuses first invalid field", pg.evaluate("document.activeElement.name") == "name")
    check("invalid fields flagged", pg.locator('[aria-invalid="true"]').count() >= 5)

    # bad email
    pg.fill("input[name=name]", "Jane Tester")
    pg.fill("input[name=org]", "Acme Agency")
    pg.fill("input[name=email]", "not-an-email")
    pg.select_option("select[name=type]", "government")
    pg.fill("textarea[name=message]", "We need Section 508 testing for a portal.")
    pg.check("input[name=consent]")
    pg.get_by_role("button", name="Send Inquiry").click()
    check("bad email rejected", pg.locator('input[name=email]').get_attribute("aria-invalid") == "true")

    # valid submit -> FormSubmit (mocked success)
    sent = []
    def ok_route(route):
        sent.append(unquote_plus(route.request.post_data or ''))
        route.fulfill(status=200, content_type="application/json", body='{"success":true}')
    pg.route("https://script.google.com/**", ok_route)
    pg.fill("input[name=email]", "jane@acme.gov")
    pg.check("input[value='Testing and quality assurance']")
    pg.fill("input[name=project]", "RFQ-123")
    pg.get_by_role("button", name="Send Inquiry").click()
    pg.wait_for_timeout(800)
    check("form posts to FormSubmit", len(sent) == 1)
    if sent:
        j = sent[0]
        check("payload has all fields", all(x in j for x in ["Jane Tester", "jane@acme.gov", "RFQ-123", "Testing and quality assurance", "Section 508"]), j[:200])
        check("subject has type + org", "Website inquiry: Government opportunity" in j and "Acme Agency" in j)
        check("visitor email sent for reply-to", "Email=jane@acme.gov" in j)
        check("no third-party form service", "formsubmit" not in ctx.request.get(BASE + "/assets/main.js").text())
    check("success message shown", "inquiry was sent" in pg.locator(".form-status").inner_text())
    check("form reset after send", pg.input_value("input[name=name]") == "")
    check("button re-enabled", pg.get_by_role("button", name="Send Inquiry").is_enabled())

    # honeypot: bot fills hidden field -> nothing sent
    pg.goto(BASE + "/contact")
    sent.clear()
    for sel, v in [("input[name=name]", "Bot"), ("input[name=org]", "Spam"), ("input[name=email]", "b@b.co"), ("textarea[name=message]", "spam")]:
        pg.fill(sel, v)
    pg.select_option("select[name=type]", "general"); pg.check("input[name=consent]")
    pg.evaluate("document.querySelector('input[name=_honey]').value='x'")
    pg.get_by_role("button", name="Send Inquiry").click(); pg.wait_for_timeout(500)
    check("honeypot blocks bots", len(sent) == 0)
    pg.unroute("https://script.google.com/**")

    # service down -> mailto fallback
    pg.goto(BASE + "/contact")
    pg.route("https://script.google.com/**", lambda r: r.fulfill(status=500, body="err"))
    for sel, v in [("input[name=name]", "Jane Tester"), ("input[name=org]", "Acme Agency"), ("input[name=email]", "jane@acme.gov"), ("textarea[name=message]", "Need help")]:
        pg.fill(sel, v)
    pg.select_option("select[name=type]", "government"); pg.check("input[name=consent]")
    pg.get_by_role("button", name="Send Inquiry").click(); pg.wait_for_timeout(800)
    check("failure never opens mail app", pg.url.startswith(BASE), pg.url)
    check("failure shows clear error", "could not be sent" in pg.locator(".form-status").inner_text())
    check("form data kept after failure", pg.input_value("input[name=name]") == "Jane Tester")
    pg.unroute("https://script.google.com/**")

    # ?type= preselect
    pg.goto(BASE + "/contact?type=capability")
    check("?type=capability preselects option", pg.input_value("select[name=type]") == "capability")

    # FAQ
    pg.goto(BASE + "/contact")
    faq = pg.locator("details.faq").first
    faq.locator("summary").click()
    check("FAQ expands", faq.get_attribute("open") is not None)

    # video chapters + loops
    pg.goto(BASE + "/")
    pg.wait_for_function("document.getElementById('intro-video').readyState>=1", timeout=10000)
    check("10 chapters incl. products", pg.locator(".chap").count() == 10 and pg.locator(".chap", has_text="Products").count() == 1)
    pg.locator(".chap", has_text="Products").click(); pg.wait_for_timeout(400)
    ct = pg.evaluate("document.getElementById('intro-video').currentTime")
    check("chapter button seeks video", 33.5 < ct < 35.5, ct)
    check("chapter marked active", pg.locator(".chap.active").inner_text() == "Products")
    dur = pg.evaluate("document.getElementById('intro-video').duration")
    check("video is the new ~55s cut", 53 < dur < 58, dur)
    pg.evaluate("document.getElementById('intro-video').pause()")
    check("video has captions track", pg.locator("#intro-video track[kind=captions]").count() == 1)
    pg.goto(BASE + "/services")
    check("4 demo loops on services page", pg.locator("video.loop").count() == 4)
    pg.goto(BASE + "/packages")
    check("7 packages incl. software, staffing, maintenance", pg.locator(".pkg").count() == 7 and all(x in pg.content() for x in ["Software Launch", "Dedicated Team", "Managed IT &amp; Cloud", "Care &amp; Maintenance"]))
    check("demo loops are muted", pg.evaluate("[...document.querySelectorAll('video.loop')].every(v=>v.muted)"))

    # packages -> contact prefill, capability statement PDF
    pg.goto(BASE + "/packages")
    pg.get_by_role("link", name="Request", exact=True).first.click(); pg.wait_for_load_state()
    check("package link preselects type", pg.input_value("select[name=type]") == "package")
    check("package link prefills project", "AI Readiness Assessment" in pg.input_value("input[name=project]"))
    r = ctx.request.get(BASE + "/assets/NoorSync-Capability-Statement.pdf")
    check("capability statement PDF served", r.status == 200 and r.body()[:4] == b"%PDF")
    pg.goto(BASE + "/work-with-us")
    check("UEI and CAGE shown", "QWFADGY7HNV8" in pg.content() and "248H6" in pg.content())

    # brand consistency + old URL redirects
    for path in PAGES:
        pg.goto(BASE + path)
        check(f"{path} uses official logo", pg.locator('.site-header img[src="/assets/brand/noorsync-logo-dark.svg"]').count() == 1)
    pg.goto(BASE + "/capabilities"); pg.wait_for_url("**/services**", timeout=5000)
    check("old /capabilities redirects to /services", pg.url.rstrip("/").endswith("/services"), pg.url)
    pg.goto(BASE + "/government-contracting"); pg.wait_for_url("**/work-with-us**", timeout=5000)
    check("old /government-contracting redirects", pg.url.rstrip("/").endswith("/work-with-us"), pg.url)
    css = ctx.request.get(BASE + "/assets/style.css").text()
    check("site palette matches brand", all(c in css.lower() for c in ["#070b18", "#22d3ee", "#a78bfa", "#0e7490", "#6d28d9"]))

    # keyboard: skip link
    pg.goto(BASE + "/")
    pg.keyboard.press("Tab")
    check("skip link is first tab stop", pg.evaluate("document.activeElement.className") == "skip")

    check("no JS errors (desktop)", not errors, errors[:3])

    # mobile
    m = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    m.route("**/*", block_external)
    mp = m.new_page()
    merr = []
    mp.on("pageerror", lambda e: merr.append(str(e)))
    for path in PAGES:
        mp.goto(BASE + path)
        check(f"mobile {path} no horizontal overflow", mp.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"),
              mp.evaluate("document.documentElement.scrollWidth"))
    mp.goto(BASE + "/")
    check("mobile nav hidden initially", not mp.locator("#nav").is_visible() or mp.evaluate("getComputedStyle(nav).visibility") == "hidden")
    mp.click(".menu-btn")
    mp.wait_for_timeout(400)
    check("mobile menu opens", mp.locator(".menu-btn").get_attribute("aria-expanded") == "true" and mp.locator("#nav a[href='/about']").is_visible())
    mp.screenshot(path="/tmp/noorsync-e2e-mobile-menu.png")
    mp.locator("#nav a[href='/about']").click()
    mp.wait_for_load_state()
    check("mobile menu link navigates", mp.url.endswith("/about"), mp.url)
    mp.goto(BASE + "/")
    mp.click(".menu-btn"); mp.keyboard.press("Escape"); mp.wait_for_timeout(300)
    check("Escape closes mobile menu", mp.locator(".menu-btn").get_attribute("aria-expanded") == "false")
    check("no JS errors (mobile)", not merr, merr[:3])

    # products
    pg.goto(BASE + "/products")
    check("products page lists Habitics", pg.locator("article.product#habitics").count() == 1)
    hl = pg.locator("#habitics a.btn-product")
    check("Habitics link opens habitics.com in new tab", hl.get_attribute("href") == "https://habitics.com" and hl.get_attribute("target") == "_blank" and "noopener" in (hl.get_attribute("rel") or ""))
    check("Habitics platform status is accurate", [x.inner_text().replace("\n", " ") for x in pg.locator("#habitics .plat li").all()] == ["Web Available", "iPhone Coming soon", "Android Coming soon"])
    check("placeholder for more products", pg.locator(".product-soon").count() == 1)
    check("trademark disclaimer present", "trademarks of Apple Inc." in pg.content() and "trademarks of Google LLC" in pg.content())
    pg.goto(BASE + "/")
    check("home has 5 service pillars + products tile", pg.locator(".pillar").count() == 6 and pg.locator(".pillar-products").count() == 1)
    check("home features Habitics", pg.locator("#habitics").count() == 1)
    pg.goto(BASE + "/contact?type=product")
    check("product inquiry prefill", pg.locator("select[name=type]").input_value() == "product")
    pg.goto(BASE + "/contact?type=package&pkg=managed-it")
    check("managed IT package prefill", "Managed IT" in pg.locator("input[name=project]").input_value())
    for path in ["/", "/services", "/about", "/work-with-us", "/packages", "/contact", "/products"]:
        pg.goto(BASE + path); txt = pg.locator("main").inner_text().lower()
        risky = [w for w in ["we guarantee", "guaranteed results", "every time", "certified", "award-winning", "#1", "best in", "trusted by", "no hand-offs", "100%"] if w in txt]
        check(f"{path} has no risky absolute claims", not risky, risky)

    # full-page screenshots for visual review
    for path, name in [("/", "home"), ("/services", "capabilities"), ("/work-with-us", "contracting"), ("/about", "about"), ("/contact", "contact")]:
        pg.goto(BASE + path)
        pg.evaluate("document.querySelectorAll('.reveal').forEach(e=>e.classList.add('in'))")
        pg.wait_for_timeout(700)
        pg.screenshot(path=f"/tmp/noorsync-e2e-{name}.png", full_page=True)
    b.close()

passed = sum(1 for r in results if r[1])
for n, ok, d in results:
    if not ok:
        print("FAIL", n, "->", d)
print(f"\n{passed}/{len(results)} checks passed")
