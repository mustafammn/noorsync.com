"""End-to-end tests for the NoorSync site (mirrors GitHub Pages URL handling)."""
import re, sys
from urllib.parse import urlparse, parse_qs, unquote
from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8766"
AXE = open("/tmp/node_modules/axe-core/axe.min.js").read()
PAGES = {
    "/": "Software quality engineering",
    "/capabilities": "Software quality engineering and program support",
    "/government-contracting": "Government and commercial contracting",
    "/about": "Founder-led quality engineering",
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
    pg.on("console", lambda m: m.type == "error" and "net::ERR_FAILED" not in m.text and "404 (Not Found)" not in m.text and errors.append(m.text))

    internal_links = set()
    for path, h1 in PAGES.items():
        r = pg.goto(BASE + path)
        check(f"{path} loads 200", r.status == 200, r.status)
        check(f"{path} H1", h1.lower() in pg.locator("h1").inner_text().lower(), pg.locator("h1").inner_text())
        check(f"{path} single H1", pg.locator("h1").count() == 1)
        check(f"{path} title + meta description", pg.title() and pg.locator('meta[name=description]').get_attribute("content"))
        check(f"{path} canonical", (pg.locator("link[rel=canonical]").get_attribute("href") or "").startswith("https://noorsync.com"))
        check(f"{path} header + footer", pg.locator(".site-header").count() == 1 and pg.locator(".site-footer").count() == 1)
        if path in ("/", "/capabilities", "/government-contracting", "/about", "/contact"):
            cur = pg.locator('#nav a[aria-current="page"]')
            check(f"{path} nav marks current page", cur.count() == 1)
        for a in pg.locator("a[href]").all():
            href = a.get_attribute("href")
            if href.startswith("/"):
                internal_links.add(href)
        # images/icons, no horizontal overflow
        check(f"{path} no horizontal overflow (desktop)", pg.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
        # accessibility (axe, WCAG A/AA)
        pg.add_script_tag(content=AXE)
        res = pg.evaluate("async () => (await axe.run(document, {runOnly:['wcag2a','wcag2aa','wcag21aa']})).violations.map(v => v.id + ' (' + v.nodes.length + ')')")
        check(f"{path} axe WCAG AA", not res, res)

    # every internal link and anchor resolves
    for href in sorted(internal_links):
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
    check("tel link", pg.locator('a[href="tel:+16503704040"]').count() >= 1)

    # CTA navigation from home
    pg.goto(BASE + "/")
    pg.get_by_role("link", name="Discuss an Opportunity").first.click()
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

    # valid submit -> mailto
    pg.fill("input[name=email]", "jane@acme.gov")
    pg.check("input[value='Accessibility Testing']")
    pg.fill("input[name=project]", "RFQ-123")
    mail = []
    pg.get_by_role("button", name="Send Inquiry").click()
    pg.wait_for_timeout(500)
    mt = pg.evaluate("document.getElementById('inquiry') && document.getElementById('inquiry').dataset.mailto")
    if mt: mail.append(mt)
    check("success message shown", "email app" in pg.locator(".form-status").inner_text())
    if mail:
        q = parse_qs(urlparse(mail[0]).query)
        body = unquote(q.get("body", [""])[0])
        check("mailto goes to hello@noorsync.com", mail[0].startswith("mailto:hello@noorsync.com"), mail[0][:60])
        check("mailto subject has type + org", "Government opportunity" in q["subject"][0] and "Acme Agency" in q["subject"][0], q["subject"][0])
        check("mailto body has all fields", all(s in body for s in ["Jane Tester", "jane@acme.gov", "RFQ-123", "Accessibility Testing", "Section 508"]))
    else:
        check("mailto captured", False, "could not capture mailto navigation")

    # ?type= preselect
    pg.goto(BASE + "/contact?type=capability")
    check("?type=capability preselects option", pg.input_value("select[name=type]") == "capability")

    # FAQ
    pg.goto(BASE + "/contact")
    faq = pg.locator("details.faq").first
    faq.locator("summary").click()
    check("FAQ expands", faq.get_attribute("open") is not None)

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

    # full-page screenshots for visual review
    for path, name in [("/", "home"), ("/capabilities", "capabilities"), ("/government-contracting", "contracting"), ("/about", "about"), ("/contact", "contact")]:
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
