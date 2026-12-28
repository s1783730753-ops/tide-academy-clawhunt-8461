"""Real Chromium test, run in a fresh browser context, local HTTP origin only."""
import json, os, platform, sys, threading
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from playwright.sync_api import sync_playwright, expect

root=Path(__file__).resolve().parents[1]
data=json.loads((root/"02-input/courses.json").read_text())
c=data[0]
correct=[next(i for i,o in enumerate(q["options"]) if o["correct"]) for q in c["quiz"]]
report={"tests":[]}
class Handler(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(("127.0.0.1",0),partial(Handler,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f"http://127.0.0.1:{server.server_port}/03-reference/"
def check(name,condition=True):
    assert condition, name
    report["tests"].append(name)
def answer(page,score):
    arr=[a if i<score else (a+1)%4 for i,a in enumerate(correct)]
    for i,a in enumerate(arr):page.locator(f'input[name="q{i}"][value="{a}"]').check()
    expect(page.locator("#submit")).to_be_enabled()
    page.locator("#submit").click()
    expect(page.locator("#quiz-result")).to_contain_text(f"{score}/5")
with sync_playwright() as p:
    launch={"headless":True}
    if os.environ.get("BROWSER_EXE"):launch["executable_path"]=os.environ["BROWSER_EXE"]
    browser=p.chromium.launch(**launch)
    report["environment"]={"browser":browser.version,"platform":platform.platform(),"python":sys.version.split()[0]}
    context=browser.new_context(viewport={"width":1440,"height":1040})
    page=context.new_page()
    errors=[];external=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("request",lambda req:external.append(req.url) if not req.url.startswith(f"http://127.0.0.1:{server.server_port}/") else None)
    page.goto(url)
    expect(page.locator(".course")).to_have_count(12)
    expect(page.locator('[data-stat="lessons"]')).to_have_text("0 / 48")
    check("12 initial cards and 0/48 study statistics")
    page.screenshot(path=str(root/"evidence/desktop-1440.png"),full_page=False)
    page.locator("#search").fill("Visual hierarchy");expect(page.locator(".course")).to_have_count(1)
    page.locator("#category").select_option("data");expect(page.locator(".course")).to_have_count(0)
    expect(page.locator(".empty")).to_be_visible();page.locator("#empty-clear").click()
    expect(page.locator(".course")).to_have_count(12);check("Cross-language search, combined filter, empty and clear")
    page.locator('[data-bookmark="layout"]').click();expect(page.locator('[data-stat="saved"]')).to_have_text("1")
    page.locator('[data-mode="saved"]').click();expect(page.locator(".course")).to_have_count(1)
    page.locator('[data-open="layout"]').click()
    expect(page.locator("#submit")).to_be_disabled();check("Bookmark and saved-mode filter")
    answer(page,5);expect(page.locator("#certificate")).not_to_have_class("certificate unlocked")
    check("5/5 before four lessons cannot unlock")
    page.locator("#mark").click();expect(page.locator("#mark")).to_be_disabled();check("Completion button becomes idempotent")
    page.locator("#back").click();page.locator('[data-open="layout"]').click();expect(page.locator("#lesson-title")).to_have_text(c["lessons"][1]["title"]["zh"])
    check("Resume goes to first unfinished lesson")
    for l in c["lessons"][1:]:
        page.locator(f'[data-lesson="{l["id"]}"]').click()
        page.locator("#mark").click()
    expect(page.locator("#certificate")).to_have_class("certificate unlocked");check("4/4 + 5/5 unlock")
    page.locator("#back").click();expect(page.locator('[data-stat="lessons"]')).to_have_text("4 / 48");expect(page.locator('[data-stat="certs"]')).to_have_text("1");check("Aggregate 4/48 and one certificate")
    page.locator("#lang").click();expect(page.locator("#page-title")).to_have_text("Your learning space")
    page.reload();expect(page.locator("#page-title")).to_have_text("Your learning space");expect(page.locator('[data-stat="lessons"]')).to_have_text("4 / 48");expect(page.locator('[data-stat="certs"]')).to_have_text("1");expect(page.locator('[data-stat="saved"]')).to_have_text("1");check("Language, best, bookmarks and progress survive reload")
    page.locator("#reset").click();expect(page.locator("#confirm")).to_be_visible();page.locator("#reset-cancel").click();expect(page.locator('[data-stat="lessons"]')).to_have_text("4 / 48");check("Cancelled reset retains state")
    page.locator("#reset").click();page.locator("#reset-confirm").click();expect(page.locator('[data-stat="lessons"]')).to_have_text("0 / 48");expect(page.locator('[data-stat="saved"]')).to_have_text("0");expect(page.locator("#page-title")).to_have_text("Your learning space");check("Confirmed reset clears progress and keeps language")
    page.locator('[data-open="layout"]').click()
    for l in c["lessons"]:
        page.locator(f'[data-lesson="{l["id"]}"]').click();page.locator("#mark").click()
    answer(page,3);expect(page.locator("#certificate")).not_to_have_class("certificate unlocked");check("3/5 at 4/4 remains locked")
    page.locator("#retry").click();expect(page.locator("#submit")).to_be_disabled()
    answer(page,4);expect(page.locator("#certificate")).to_have_class("certificate unlocked");check("Retry with exact threshold 4/5 unlocks")
    page.locator("#retry").click();answer(page,0);expect(page.locator("#certificate")).to_have_class("certificate unlocked");expect(page.locator("#certificate")).to_contain_text("4/5");check("Worse retry preserves best and eligibility")
    page.screenshot(path=str(root/"evidence/learning-1440.png"),full_page=False)
    page.locator("#back").click()
    for width in [1440,390,320]:
        page.set_viewport_size({"width":width,"height":844})
        check(f"Catalog no horizontal scroll at {width}",page.evaluate("document.documentElement.scrollWidth<=innerWidth"))
        if width==390:page.screenshot(path=str(root/"evidence/mobile-390.png"),full_page=False)
        if width==320:page.screenshot(path=str(root/"evidence/mobile-320.png"),full_page=False)
        page.locator('[data-open="layout"]').click()
        check(f"Learning workspace no horizontal scroll at {width}",page.evaluate("document.documentElement.scrollWidth<=innerWidth"))
        if width==320:page.screenshot(path=str(root/"evidence/learning-320.png"),full_page=False)
        page.locator("#back").click()
    page.locator("#search").focus();check("Visible keyboard focus", page.locator("#search").evaluate("(e)=>getComputedStyle(e).outlineStyle!=='none'"))
    check("No uncaught browser errors",errors==[])
    check("No external network requests",external==[])
    context.close();browser.close()
report["passed"]=len(report["tests"])
(root/"evidence/browser-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
print(json.dumps(report,ensure_ascii=False,indent=2))
server.shutdown()
