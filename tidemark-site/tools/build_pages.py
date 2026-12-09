#!/usr/bin/env python3
"""Writes index.html (home) and the three profession pages from one template, so shared structure stays identical.
Run from anywhere: python3 tools/build_pages.py"""
import os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTACT_URL = "https://go.oncehub.com/Tidemark"   # the firm booking link used on tidemarkfp.com
PHONE = "888.791.0197"
MONTHS = "JFMAMJJASOND"
MONTH_NAMES = ["January","February","March","April","May","June","July","August","September","October","November","December"]

def head(title, search):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<link rel="stylesheet" href="site.css">
</head>
<body>
<div class="meter" aria-hidden="true"></div>
"""

def header(current, nav=None, call=None):
    items = [("equity.html","Equity compensation"),("biotech.html","Biotech executives"),("engineers.html","Engineers"),("team.html","Our team"),("process.html","Process and fees"),("advisors.html","For advisors")]
    if nav: items = nav
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==current else ""}>{t}</a>' for h,t in items)
    cta = f'<a class="call" href="{call}" target="_blank" rel="noopener">Book a call</a>' if call else '<a class="call" href="#contact">Book a call</a>'
    return f"""<header class="top" id="top">
  <div class="w">
    <a class="mark" href="index.html" aria-label="Tidemark Financial Partners home">
      <img class="lt" src="img/logo-light.png" alt="Tidemark Financial Partners" width="900" height="144">
      <img class="dk" src="img/logo.png" alt="" width="900" height="144">
    </a>
    <nav aria-label="Main">{nav}{cta}</nav>
  </div>
</header>
"""

def footer(extra=""):
    return f"""<footer>
  <div class="w">
    <p class="draft">Draft for compliance review. Not approved for public use.</p>
    <p>Investment advice offered through Tidemark LLC, an SEC-registered investment adviser. Registration does not imply a particular level of skill or training. Information on this page is for educational purposes and is not individualized investment, tax, or legal advice. Tidemark does not provide legal or tax advice; please consult your attorney or tax professional about your own situation. Advisory services are provided only under a written agreement. Investing involves risk, including the possible loss of principal.</p>
    {extra}
    <p>Landscape imagery on this page is illustrative and was created with AI image tools. It does not depict a specific location, company, event, client, or outcome.</p>
    <p>Form ADV Part 2A and Form CRS are available at tidemarkfp.com and adviserinfo.sec.gov.</p>
    <p class="pages"><a href="index.html">Home</a><a href="home-b.html">Home option B</a><a href="home-c.html">Home option C</a><a href="equity.html">Equity compensation</a><a href="biotech.html">Biotech executives</a><a href="engineers.html">Engineers</a><a href="team.html">Our team</a><a href="process.html">Process and fees</a><a href="advisors.html">For advisors</a></p>
  </div>
</footer>
<script src="site.js"></script>
</body>
</html>
"""

def contact(h2, sub, button, url=None, tel=None):
    return f"""<section class="contact band" id="contact" data-prog>
  <div class="bg" aria-hidden="true"><img src="img/tideline.jpg" alt="" width="2000" height="1125"></div>
  <div class="w contact-grid on-dark" style="background:none">
    <div class="stack">
      <h2 class="d2 two-line">{h2}</h2>
      {f'<p class="lede">{sub}</p>' if sub else ''}
    </div>
    <div class="reach">
      <a class="btn btn-light" href="{url or CONTACT_URL}" target="_blank" rel="noopener">{button}</a>
      <p class="tel">{tel or PHONE}</p>
      <p class="note">San Diego and the Central Coast. In person or virtual.</p>
    </div>
  </div>
</section>
"""

def cmp_bar(label, w, k=False):
    return f'<span>{label}<i{" class=\"k\"" if k else ""} style="--w:{w}%"></i></span>'

CASES = [
 dict(fig='<p class="fig" data-count="170700" data-pre="$">$170,700</p>', h="The withholding gap at an IPO",
      bars=cmp_bar("Withheld: $322,300",65)+cmp_bar("Owed under these assumptions: $493,000",100,True),
      lead="Double-trigger RSUs settle and $1,000,000 of income arrives in one day.",
      math="Withheld at the flat supplemental rates of 22% federal and 10.23% California: $322,300. Tax at assumed marginal rates of 37% federal and 12.3% California: $493,000. The difference is $170,700.",
      plan="The gap was known before the shares settled. A tax reserve was funded from the first sale window and the estimated payment was put on the calendar."),
 dict(fig='<p class="fig">92% to 44%</p>', h="A sale plan signed before the lockup ends",
      bars=cmp_bar("Before the plan: 92% in one stock",92,True)+cmp_bar("After the plan: 44%",44),
      lead="A household worth $8.2 million holds $7.5 million of it in one stock.",
      math="The plan sets aside $1.6 million for two years of spending and taxes, moves $3.0 million into a diversified portfolio over 18 months, and keeps $3.6 million in the company. If the stock fell by half, the household would lose $3.75 million at 92% and $1.8 million under the plan. Figures are before tax on the sales.",
      plan="The engineer still owns a large position in a company they believe in. The mortgage, the tax bill, and the next two years no longer depend on its price."),
 dict(fig='<p class="fig">$80,000 against $400,000</p>', h="The first sale window",
      bars=cmp_bar("Regret on the 10,000 shares sold: $80,000",20)+cmp_bar("Gain on the 50,000 shares kept: $400,000",100,True),
      lead="An employee sells 10,000 shares at $107. An hour later the price is $115.",
      math="The regret is 10,000 shares times $8, or $80,000. The same hour added $8 to each of the 50,000 shares they kept, or $400,000.",
      plan="The shares sold were the floor: the house, two years of cash, the tax reserve. The plan said in advance how many to sell at any price, so the next window was not a new argument."),
]
SAMPLE_FINE = "Sample numbers for illustration, based on situations we see with SpaceX employees. They are not any client’s actual position or result, and they are not a promise of any outcome. Tax figures use only the assumptions stated and will differ for you. These hypothetical situations are based on real-life examples. Names and circumstances have been changed. They are for general information only, not individual advice or recommendations. Consult your advisor about strategies appropriate for you."
HYPO_FINE = "These hypothetical situations are based on real-life examples. Names and circumstances have been changed. They are for general information only, not individual advice or recommendations, and they are not a promise of any outcome. Consult your advisor about strategies appropriate for you."
NONAFF = "<p>Tidemark Financial Partners and its advisors are independent of and are not affiliated with, sponsored by, or endorsed by SpaceX or any other company or publication referenced on this page.</p>"

def cases(full):
    out = []
    for c in CASES:
        body = f'{c["fig"]}<h3>{c["h"]}</h3><div class="cmp" role="img" aria-label="{c["h"]}, comparison bars">{c["bars"]}</div><p>{c["lead"]}</p>'
        if full: body += f'<h4>The arithmetic</h4><p>{c["math"]}</p><h4>What the plan did</h4><p>{c["plan"]}</p>'
        else: body += '<a class="more" href="equity.html#cases">See the arithmetic</a>'
        out.append(f'<article class="case">{body}</article>')
    return f'<div class="cases" data-prog>{"".join(out)}</div>'

# ------------------------------------------------------------------ home
def mini_rows(rows):
    out = ""
    for on, hi in rows:
        out += '<div class="mini-row">' + "".join(f'<i class="{"hi" if m in hi else "on" if m in on else ""}" style="--at:{.1 + m / 12 * .3:.3f}"></i>' for m in range(12)) + "</div>"
    return f'<div class="mini-rows">{out}</div>'

def home():
    eq = mini_rows([r[1:] for r in EQUITY["rows"]])
    bio = mini_rows([r[1:] for r in BIOTECH["rows"]])
    eng = '<svg viewBox="0 0 240 78" role="img" aria-label="A falling account balance line crossing a level monthly income line"><path d="M4 30H236" stroke="#EBDDC2" pathLength="1"/><path d="M4 10C70 14 150 34 236 72" stroke="#8CC4DE" pathLength="1"/></svg>'
    doors = f"""<div class="doors" data-prog>
      <a class="door lead" href="equity.html">
        <span class="tag">Tech professionals</span>
        <h3>Equity compensation</h3>
        <p>RSUs, ISOs, tender offers, and lockups. We turn your grant history into a calendar with tax estimates on it.</p>
        <div class="mini" aria-hidden="true">{eq}<p class="cap">Vests, windows, a tender offer, estimated tax dates, the ISO cutoff: one illustrative year.</p></div>
        <span class="more">For tech professionals</span>
      </a>
      <a class="door" href="biotech.html">
        <span class="tag">Biotech executives</span>
        <h3>Options and insider windows</h3>
        <p>Options, blackout windows, and a share price tied to one readout. We plan around the calendar your company already runs on.</p>
        <div class="mini" aria-hidden="true">{bio}<p class="cap">Blackouts, a readout, and 10b5-1 sales that keep running.</p></div>
        <span class="more">For biotech executives</span>
      </a>
      <a class="door" href="engineers.html">
        <span class="tag">Engineers</span>
        <h3>RSUs, pension, and retirement</h3>
        <p>RSUs while you are working, then pension elections, company stock in your 401(k), and a retirement date you want to see the math behind.</p>
        <div class="mini" aria-hidden="true">{eng}<p class="cap">Lump sum against monthly income, at an assumption you can change.</p></div>
        <span class="more">For engineers</span>
      </a>
    </div>"""
    return head("Tidemark Home and Profession Pages", "Draft home page for Tidemark Financial Partners, a San Diego wealth management firm for people paid in equity. A pinned coastal scene moves from afternoon to golden hour as you scroll, then three profession pages for equity-compensated tech professionals, biotech executives and engineers, sample-number case studies, and a contact band.") + header("index.html") + f"""<main>
<div class="hero-track" id="track" data-lead>
  <section class="hero" id="hero" aria-label="Introduction">
    <div class="plane fill-sun" aria-hidden="true"></div>
    <div class="plane p-back" aria-hidden="true"><img src="img/pier-back.jpg" alt="" width="2400" height="1350"><img class="sun" src="img/pier-gold-back.jpg" alt="" width="2400" height="1350"></div>
    <div class="plane scrim" aria-hidden="true"></div>
    <div class="plane topfade" aria-hidden="true"></div>
    <div class="plane p-mid" aria-hidden="true"><img src="img/pier-mid.webp" alt="" width="2400" height="1350"><img class="sun" src="img/pier-gold-mid.webp" alt="" width="2400" height="1350"></div>
    <div class="plane hero-copy c1" id="c1"><div class="w">
      <p class="byline">Fee-Only · Fiduciary · Independent</p>
      <h1 class="d1 two-line">Specialized advice for <em>specialized professionals.</em></h1>
      <p class="lede">We plan for people paid in equity: RSUs, stock options, tender offers, lockups, and the tax dates attached to each. Several of our advisors, including our managing partner, specialize in it.</p>
      <div class="cta-row"><a class="btn btn-light" href="#contact">Talk with us</a><a class="more" href="#who">See who we work with</a></div>
    </div></div>
    <div class="plane hero-copy c2" aria-hidden="true"><div class="w">
      <p class="d1 two-line">Paid in equity. <em>Taxed on a schedule.</em></p>
      <p>The grant letter says what you were given. It does not say what to do when the window opens.</p>
    </div></div>
    <div class="plane p-fore" aria-hidden="true"><img src="img/pier-fore.webp" alt="" width="2400" height="1350"><img class="sun" src="img/pier-gold-fore.webp" alt="" width="2400" height="1350"></div>
    <div class="plane endfade" aria-hidden="true"></div>
    <span class="cue" aria-hidden="true"></span>
  </section>
</div>

<div class="press"><div class="w"><span>Featured on</span><b>The Wall Street Journal</b><b>Bloomberg</b><b>Forbes</b><b>U.S. News &amp; World Report</b><b>Nasdaq</b><b>Yahoo Finance</b><b>AARP</b><b>San Diego Magazine</b></div></div>

<section class="band foam" id="proof">
  <div class="w">
    <h2 class="d2 head">What you can check before you call us.</h2>
    <ul class="proof">
      <li><b>$462 million</b><p>managed for clients, as reported in our Form ADV, as of December 31, 2025.</p></li>
      <li><b>0.50% to 1.50%</b><p>a year for investment management, planning included. <a href="process.html#fees">Our fees are published</a>.</p></li>
      <li><b>Fee-only fiduciary</b><p>Independent and SEC-registered. Our record is public at adviserinfo.sec.gov, CRD 327611.</p></li>
      <li><b>Twelve people</b><p>CFP®, CFA®, AIF®, CDFA®, and CEPA® professionals in San Diego and the Central Coast. <a href="team.html">Meet them</a>.</p></li>
    </ul>
  </div>
</section>

<section class="band" id="who">
  <div class="w">
    <h2 class="d2 head">We help tech professionals, biotech executives, and engineers make the decisions their compensation creates.</h2>
    {doors}
  </div>
</section>

<section class="band" id="team">
  <div class="w">
    <div class="stack head">
      <h2 class="d2 two-line">One firm. <em>Each advisor with a field they know from the inside.</em></h2>
      <p class="lede">You work with one advisor who knows your kind of compensation. Behind them: an in-house investment desk led by a CFA® charterholder, and a client service team in San Diego and on the Central Coast.</p>
    </div>
    {faces()}
    <div class="cta-row" style="margin-top:36px"><a class="btn btn-ink" href="team.html">Meet the whole team</a><a class="more" href="process.html">How we work and what it costs</a></div>
  </div>
</section>

<section class="band tint" id="cases">
  <div class="w">
    <div class="stack head">
      <p class="tag">Case studies, with sample numbers</p>
      <h2 class="d2 two-line">Concentrated stock. <em>Decisions with a date on them.</em></h2>
      <p class="lede">Three situations from our work with SpaceX employees, with the arithmetic written out.</p>
    </div>
    {cases(False)}
    <div class="people">
      <a class="person" href="biotech.html#cases"><span class="tag">Biotech executives, hypothetical</span><h3>Joe’s 90-day clock</h3><p>Joe, 47, is changing companies weeks before a trial readout. His vested options expire about 90 days after his last day, and exercising before the data means paying cash and tax for shares that could fall sharply.</p><span class="more">Read Joe’s case</span></a>
      <a class="person" href="engineers.html#cases"><span class="tag">Engineers, hypothetical</span><h3>Carl’s one-time election</h3><p>Carl, 59, has a pension that offers a lump sum or monthly income, a spouse two years younger, company stock in his 401(k), and vested RSUs he has never sold. The election is generally permanent.</p><span class="more">Read Carl’s case</span></a>
    </div>
    <p class="fine">{SAMPLE_FINE}</p>
  </div>
</section>

<section class="band foam" id="about">
  <div class="w about">
    <h2 class="d2">We create individualized strategies because a one-size-fits-all approach does not fit everyone.</h2>
    <div class="stack">
      <p class="lede">Tidemark Financial Partners is an independent wealth management and comprehensive financial planning services firm. Our specialty is developing holistic plans that incorporate your unique employer benefits and equity compensation. Our team is dedicated to the specific guidance that can answer your questions and help provide your family with confidence.</p>
      <a class="more dash" href="#contact">Get in touch</a>
    </div>
  </div>
</section>

<section class="on-dark manifesto" id="relationships">
  <div class="w">
    <h2 class="say" data-words>Relationships are the core of our business.</h2>
    <div class="after">
      <p>Success for our clients takes a long-term relationship: learning about you and your family, your goals and your values, both today and for the long term.</p>
      <p>Then we apply that relationship to a deep understanding of your specific industry. Whatever stage of life you are in, we can help you define where you are today and where you see yourself tomorrow.</p>
    </div>
  </div>
</section>

{contact('The path to your goals starts here. <em>Building your future starts now.</em>', '', 'Book a call')}
</main>
""" + footer(NONAFF)

# ------------------------------------------------------------------ profession pages
def year(p):
    mo = '<div class="yr-row mo" aria-hidden="true"><span></span>' + "".join(f"<b>{m}</b>" for m in MONTHS) + "</div>"
    rows = ""
    for label, on, hi in p["rows"]:
        cells = "".join(f'<i class="{"hi" if i in hi else "on" if i in on else ""}"></i>' for i in range(12))
        rows += f'<div class="yr-row"><span>{label}</span>{cells}</div>'
    caps = "".join(f'<li{" class=\"cur\"" if i==0 else ""}><b>{MONTH_NAMES[i]}</b><p>{c}</p></li>' for i, c in enumerate(p["caps"]))
    return f"""<section class="yr" id="yr" data-lead>
  <div class="yr-pin"><div class="w">
    <div class="yr-copy">
      <p class="tag">{p["label"]}</p>
      <h1 class="d1 two-line">{p["h1"]}</h1>
      <p class="lede">{p["lede"]}</p>
      <div class="cta-row"><a class="btn btn-light" href="#contact">Book a 30-minute call</a><a class="more" href="#cases">{p["cta2"]}</a></div>
      <p class="yr-hint">Scroll to move through the year.</p>
    </div>
    <div class="yr-track" id="yrTrack"><div class="yr-panel" id="yrPanel">
      <h2>{p["year_title"]}</h2>
      <div class="yr-grid" id="yrGrid" role="img" aria-label="{p["year_alt"]}">{mo}{rows}<span class="yr-cur" aria-hidden="true"></span></div>
      <ol class="yr-caps">{caps}</ol>
      <p class="note">{p["year_note"]}</p>
    </div></div>
  </div></div>
</section>
"""

def model():
    return """<section class="eh" data-lead>
  <div class="w">
    <div class="stack">
      <p class="tag">Financial planning and strategy for engineers</p>
      <h1 class="d1 two-line">You check the assumptions. <em>So do we.</em></h1>
      <p class="lede">Salary, RSUs, a 401(k) with company stock in it, and a pension. Four systems on one employer, and a single point of failure that most plans never draw. We show the inputs, state the assumptions, and let you change one to see what moves.</p>
      <div class="cta-row"><a class="btn btn-light" href="#contact">Book a 30-minute call</a><a class="more" href="#cases">Read a case study</a></div>
    </div>
    <form class="model" id="model" aria-label="Lump sum against monthly income, illustration">
      <h2>Lump sum or monthly income: move an input.</h2>
      <div class="ins">
        <div class="field"><div class="rowb"><label for="mL">Lump sum offered</label><output id="mLOut" for="mL">$850,000</output></div><input type="range" id="mL" min="300000" max="2000000" step="10000" value="850000"></div>
        <div class="field"><div class="rowb"><label for="mM">Monthly pension</label><output id="mMOut" for="mM">$4,800</output></div><input type="range" id="mM" min="1500" max="9000" step="50" value="4800"></div>
        <div class="field"><div class="rowb"><label for="mR">Assumed return</label><output id="mROut" for="mR">5%</output></div><input type="range" id="mR" min="0" max="9" step="0.25" value="5"></div>
      </div>
      <svg class="chart" viewBox="0 0 560 222" role="img" aria-label="Lump sum balance by age if the same monthly amount is withdrawn from it">
        <line class="ax" x1="44" y1="196" x2="548" y2="196"/><line class="ax" x1="44" y1="16" x2="44" y2="196"/>
        <path class="area" id="mArea" d=""/><path class="bal" id="mLine" d=""/>
        <line class="life" x1="44" y1="208" x2="548" y2="208"/>
        <circle class="dot" id="mDot" r="5" cx="44" cy="196"/>
        <text x="44" y="12" id="mTop">$850,000</text>
        <text x="44" y="221">62</text><text x="176" y="221" text-anchor="middle">72</text><text x="309" y="221" text-anchor="middle">82</text><text x="442" y="221" text-anchor="middle">92</text><text x="548" y="221" text-anchor="end">100</text>
        <text x="548" y="204" text-anchor="end" style="fill:#EBDDC2">Monthly pension: paid for life</text>
      </svg>
      <dl>
        <div><dt>The lump sum pays that monthly amount until</dt><dd id="mAge">Age 88</dd></div>
        <div><dt>Return the lump sum needs to reach age 95</dt><dd class="b" id="mNeed">5.9% a year</dd></div>
      </dl>
      <p class="note">An illustration, not a recommendation to elect either form. It assumes withdrawals equal to the monthly pension starting at 62 and a constant return every year, with no taxes, fees, inflation, cost-of-living adjustment or survivor benefit. Actual returns vary and losses are possible. Your plan’s terms and your own figures control.</p>
    </form>
  </div>
</section>
"""

def page(p):
    lis = lambda xs, f: "".join(f(x) for x in xs)
    tri = lis(p["tri"], lambda t: f'<li><h2>{t[0]}</h2><p>{t[1]}</p><a class="more" href="{t[3]}">{t[2]}</a></li>')
    qs = lis(p["qs"], lambda q: f"<li>{q}</li>")
    gaps = lis(p["gaps"], lambda g: f'<article class="gap"><h3>{g[0]}</h3><p>{g[1]}</p><p class="help"><b>How we help:</b> {g[2]}</p></article>')
    steps = lis(p["steps"], lambda s: f'<li><h3 class="d3">{s[0]}</h3><p>{s[1]}</p></li>')
    reads = lis(p["reads"], lambda r: f"<li>{r}</li>")
    if p["key"] == "equity":
        case = f"""<div class="stack head"><p class="tag">Recent case studies, with sample numbers</p><h2 class="d2 two-line">Concentrated stock. <em>Decisions with a date on them.</em></h2><p class="lede">Three situations from our work with SpaceX employees, with the arithmetic written out.</p></div>{cases(True)}<p class="fine">{SAMPLE_FINE}</p>"""
    else:
        s = p["story"]
        blocks = lis(s["blocks"], lambda b: f"<div><h3>{b[0]}</h3><p>{b[1]}</p></div>")
        clock = lis(s["clock"], lambda c: f"<li><b>{c[0]}</b>{c[1]}</li>")
        case = f"""<div class="stack head"><p class="tag">Recent case studies, hypothetical</p><h2 class="d2">{s["title"]}</h2><p class="lede">{s["who"]}</p></div>
    <div class="clock" data-prog="draw" data-steps="li" style="--n:{len(s["clock"])}"><ol>{clock}</ol></div>
    <div class="story">{blocks}</div>{s.get("extra","")}<p class="fine">{HYPO_FINE}</p>"""
    hero = model() if p["key"] == "engineers" else year(p)
    return head(p["title"], p["search"]) + header(p["file"]) + f"""<main>
{hero}
<div class="trust"><div class="w"><b>Fee-Only · Fiduciary · Independent</b><span>Scope and fees in writing before you decide.</span><span>We do not disclose who our clients are.</span></div></div>

<section class="band" style="padding-block:clamp(56px,6vw,88px)"><div class="w"><ul class="tri">{tri}</ul></div></section>

<section class="band foam" id="why">
  <div class="w">
    <div class="stack head"><p class="tag">{p["why_tag"]}</p><h2 class="d2">{p["why_h"]}</h2><p class="lede">{p["why_p"]}</p></div>
    <ul class="qs" data-prog="draw" data-steps="li">{qs}</ul>
  </div>
</section>

<section class="band tint" id="gaps">
  <div class="w">
    <div class="stack head"><p class="tag">What often gets missed</p><h2 class="d2">Four things we often find in a first review.</h2></div>
    <div class="gaps">{gaps}</div>
    <div class="prompt"><p>{p["prompt"]}</p><a class="btn btn-ink" href="#contact">Book a 30-minute call</a></div>
  </div>
</section>

<section class="scene" data-prog aria-label="{p["scene_alt"]}">
  <div class="plane sky" aria-hidden="true"><img src="img/{p["scene"]}-back.jpg" alt="" width="2400" height="1350"></div>
  <div class="plane shade" aria-hidden="true"></div>
  <div class="plane q"><div class="w"><p class="quote">{p["quote"]}</p></div></div>
  <div class="plane land" aria-hidden="true"><img src="img/{p["scene"]}-fore.webp" alt="" width="2400" height="1350"></div>
</section>

<section class="band foam" id="process">
  <div class="w">
    <div class="stack head"><p class="tag">What working with us looks like</p><h2 class="d2">{p["steps_h"]}</h2></div>
    <ol class="steps" data-prog="draw" data-steps="li">{steps}</ol>
  </div>
</section>

<section class="band" id="cases"><div class="w">{case}</div></section>

{contact(p["contact_h"], p["contact_p"], "Book a 30-minute call")}

<section class="band" style="padding-block:clamp(56px,6vw,88px)"><div class="w stack"><p class="tag">Latest articles</p><ul class="reads">{reads}</ul><p class="note">Article links carry over from the current site.</p></div></section>
</main>
""" + footer(p.get("foot",""))

S = set
EQUITY = dict(key="equity", file="equity.html", title="Tidemark Equity Compensation Page",
 search="Draft Tidemark Financial Partners page for equity-compensated tech professionals: a year of RSU vests, trading windows, a tender offer, estimated tax dates and the ISO cutoff that you scroll through month by month, the questions people bring to a first call, four common gaps, and three sample-number case studies.",
 label="Financial planning and strategy for equity-compensated tech professionals",
 h1="Most of your net worth is in one company. <em>The decisions about it come with dates.</em>",
 lede="Double-trigger RSUs that settle the day of a liquidity event. ISOs with a strike from three 409A valuations ago. A tender offer that closes in twenty business days. Each is taxed under its own rules on its own date, and none of them waits until you feel ready.",
 cta2="See the numbers", year_title="A year in your equity", year_alt="An illustrative year: RSU vests in February, May, August and November; trading windows after each; a tender offer in June; estimated tax dates in January, April, June and September; ISO exercise cutoff in December.",
 rows=[("RSU vests",S([1,4,7,10]),S()),("Trading window open",S([1,2,4,5,7,8,10,11]),S()),("Tender offer window",S(),S([5])),("Estimated tax due",S([0,3,5,8]),S()),("ISO exercise cutoff",S(),S([11]))],
 caps=["The 15th: fourth-quarter estimated tax. If last year’s vests outran the 22% that was withheld, this is where it starts to show.",
  "A vest lands and the window opens after earnings. Sell-to-cover took care of the withholding. It did not take care of the tax.",
  "Window still open. Shares from last month’s vest carry a cost basis at the vest-day price, so selling now adds little tax. Most people hold anyway.",
  "The 15th: last year’s balance and this year’s first estimate, due the same day.",
  "Second vest. Your year-to-date income has now passed the bracket the flat withholding rate assumes.",
  "The tender offer opens. About twenty business days to decide how many shares, at a price nobody will promise you again.",
  "Window closed. Nothing to trade is not the same as nothing to plan: this is when the model gets built.",
  "Third vest. If you exercised ISOs this year, re-run the AMT projection now, with real numbers instead of January’s guesses.",
  "The 15th: third estimate. Once income is over $150,000, the safe harbor is 110% of last year’s tax.",
  "A quiet month. Check the expiration column: options granted ten years ago do not send reminders.",
  "Last vest, last full window. Whatever you meant to sell this year, this is the window to sell it in.",
  "The 31st. An ISO exercise counts in the year it happens, and so does the AMT. Selling those shares in the same calendar year removes the AMT adjustment. On January 1 that choice is gone."],
 year_note="An illustrative year. Your dates come from your own grant agreements and plan documents, and tax rules change. Not tax advice.",
 tri=[("Our process","We start with the grant agreements, the plan document, and last year’s return. Every grant goes onto one schedule before anyone talks about a portfolio.","About our process","#process"),
  ("Our specialty","Equity compensation is a core specialty of this firm. Grants, tender offers, lockups, and concentrated stock are the work we do every week, not an add-on to retirement planning.","Book a call","#contact"),
  ("Services","Projections around each exercise and vest, a written selling plan, investment management for what you diversify into, and coordination with your CPA.","What often gets missed","#gaps")],
 why_tag="Why equity-compensated professionals choose Tidemark", why_h="Six questions we hear before anyone asks about investments.",
 why_p="These are the questions people bring to a first call. If two or more are yours, and a large share of your net worth sits in one company, you are who this practice is built for.",
 qs=["Do I exercise ISOs this year, and how many before the spread puts me into AMT?",
  "How much do I tender when nobody knows whether there will be another offer, or at what price?",
  "My double-trigger RSUs all settle at the IPO. What does that W-2 look like, and what is withheld against it?",
  "Why did I owe in April when shares were withheld at every vest?",
  "If I leave, how long do I have to exercise, and what does it cost to walk out with my options?",
  "I believe in the company. How much of my net worth can sit in it before that belief is the whole plan?"],
 gaps=[("Withholding is not the tax","RSU income is withheld at the flat supplemental rate: 22% federal until you pass $1 million for the year, plus 10.23% in California. If your marginal rate is 35% or 37%, every vest leaves a gap, and it comes due in April or as an underpayment penalty before then.","We estimate the gap before each vest, set the reserve aside, and put the estimated payments on the calendar."),
  ("ISOs can create tax with no sale","Exercise and hold, and the spread between strike and fair market value counts as income for the alternative minimum tax in the year of exercise, on shares you may not be able to sell. Some of it can come back later as a credit. Later can be years.","We model several exercise sizes and show where AMT begins, so the number is chosen rather than discovered."),
  ("Options have clocks","Most plans give you about 90 days after your last day to exercise vested options. An ISO stops being an ISO three months after you leave, even if your company extends the window. And most grants expire ten years after they were made.","Every expiration goes on one calendar, with the cash to exercise and the estimated tax beside it."),
  ("There is no written sell rule","Without one, every tender offer and open window is a new argument with yourself, usually settled by that day’s price and whatever a coworker did.","We write down how much you sell, at what points, and why, before the window opens.")],
 prompt="Not sure which of these apply to you? Bring the grant summary from your equity portal to the first call and we will go through them together.",
 scene="launch", scene_alt="A line of text over a twilight sky", quote="You spent years earning this window. <em>Walk into it with the math already done.</em>",
 steps_h="We start with your documents, not a risk questionnaire.",
 steps=[("A 30-minute first call","What changed, what is coming, and whether we are the right fit. No pitch."),
  ("We read the grant agreements","Every grant: its type, strike, vesting schedule, expiration, and what happens to it when you leave."),
  ("We build the calendar","Each vest, window, expiration, and tax deadline on one page, with an estimated tax figure beside it."),
  ("You decide in advance","Written rules for how much to sell and when. We meet on a set rhythm and update them as things change.")],
 contact_h="The next window has a date. <em>Plan before it opens.</em>", contact_p="Bring your grant summary and your questions. The first call is 30 minutes, and we will tell you whether we are the right fit.",
 reads=["Understanding and addressing RSU double taxation","RSU double taxation for biotech executives"], foot=NONAFF)

BIOTECH = dict(key="biotech", file="biotech.html", title="Tidemark Biotech Executives Page",
 search="Draft Tidemark Financial Partners page for biotech executives: a year of quarterly and event blackouts, open windows, a data readout and 10b5-1 plan sales that you scroll through month by month, the questions executives bring to a first call, four common gaps, and a hypothetical case study about a 90-day option clock.",
 label="Financial planning and strategy for biotech executives",
 h1="Your net worth can move on a single readout. <em>Plan before the date.</em>",
 lede="Topline data, a PDUFA date, a partnership, a takeout: any one of them can reprice your equity before the market opens. For much of the year you are not allowed to trade, and the windows you do get are short. The planning has to be finished before the window, not during it.",
 cta2="Read a case study", year_title="A year on your company’s calendar", year_alt="An illustrative year: quarterly blackouts in January, April, July and October; an event blackout in August and September; open windows in between; a data readout in September; 10b5-1 plan sales from June through December.",
 rows=[("Quarterly blackout",S([0,3,6,9]),S()),("Event blackout",S([7,8]),S()),("Open window",S([1,2,4,5,10,11]),S()),("Data readout",S(),S([8])),("10b5-1 plan sales",S(),S([5,6,7,8,9,10,11]))],
 caps=["Quarterly blackout. The window shut before the books closed and stays shut until after earnings. Options keep vesting. You still cannot sell.",
  "The window opens, often two full trading days after the earnings release. This is the month to adopt a 10b5-1 plan, while you hold no material nonpublic information.",
  "Still open. For officers and directors the cooling-off period runs at least 90 days from adoption, so a plan signed now makes its first sale around June.",
  "Blackout again. Tax is due on the 15th whether or not you were allowed to sell shares to pay it.",
  "Open window. Every trade outside the plan still needs pre-clearance from the general counsel’s office.",
  "The first 10b5-1 sale executes. From here the plan sells on its schedule, through blackouts, without a call from you.",
  "Quarterly blackout. The plan keeps selling. Everything outside it waits.",
  "Event blackout. Database lock is close, the insider list has grown, and nobody will tell you when the window reopens.",
  "Topline readout. The stock gaps one way or the other before the open. What you sold, exercised, or left alone was decided months ago.",
  "Quarterly blackout, back to back with the event blackout. Without a plan, that is four straight months with no ability to sell.",
  "The window opens. If the data was good, this is when everyone sells at once. If it was not, this is when the underwater-options conversation starts.",
  "Last window of the year. Year-end exercises and next year’s deferral election both have a December deadline, and changing a 10b5-1 plan starts a new cooling-off period."],
 year_note="An illustrative year. Windows, blackouts and pre-clearance come from your company’s insider trading policy. A 10b5-1 plan is adopted with your counsel and broker, in an open window, and begins after a required cooling-off period. Not legal or tax advice.",
 tri=[("Our process","We start with your option agreements, your employment agreement, and the insider trading policy. The company’s calendar goes on the page first, and yours is built around it.","About our process","#process"),
  ("Our specialty","For more than 15 years we have concentrated on executives at San Diego biotech, medical device, and pharmaceutical companies: options, restricted stock, deferred compensation, and 10b5-1 plans.","Book a call","#contact"),
  ("Services","Trading-plan design alongside your counsel and broker, exercise and tax projections, deferred compensation elections, and management of what you diversify into.","What often gets missed","#gaps")],
 why_tag="Why biotech executives in San Diego choose Tidemark", why_h="The questions that come with options, insider rules, and binary events.",
 why_p="These are the questions executives bring to a first call. If two or more are yours, you are who this practice is built for.",
 qs=["Can a 10b5-1 plan keep selling through blackouts, and how long until the first trade?",
  "Do I exercise ahead of the readout, and what do I owe if the stock is cut in half the next morning?",
  "If we are acquired, what accelerates: single trigger, double trigger, or nothing?",
  "I am leaving. What happens to my vested options in 90 days, and are any of them worth exercising?",
  "I am a Section 16 officer. What do Form 4, Rule 144, and the short-swing rule do to a sale?",
  "Where do the deferred compensation balance and the ESPP shares fit with everything else?"],
 gaps=[("No trading plan before the blackout","Without a 10b5-1 plan you sell only in open windows, and an event blackout can close the one you were counting on. The plan has to be adopted while the window is open and you hold no inside information, then wait out its cooling-off period before the first sale.","We work out the amounts, prices, and dates with you, so the plan is ready to adopt with your counsel and broker in the next open window."),
  ("Exercising into a readout","Exercise ISOs before data and the spread is measured for AMT at the pre-readout price. If the trial misses, the share price resets. The tax, in many cases, does not.","We set a dollar limit on what you put at risk before the news, and write it down."),
  ("Acceleration terms nobody read","Single trigger, double trigger, or board discretion: it is in the plan and your employment agreement, not in the offer-letter summary. A deal can also put several years of equity into one tax year and, for some executives, raise the 280G question.","We read the agreements and model the payout, including a cash-plus-CVR structure, before a deal is announced."),
  ("Options left behind at a job change","Vested options usually expire about 90 days after your last day. ISOs exercised more than three months out are taxed as nonqualified options. If you resign during a blackout, the clock runs anyway.","We give you a dated checklist for the window before you give notice.")],
 prompt="Not sure which of these apply to you? Bring your option summary and your company’s trading calendar to the first call and we will go through them together.",
 scene="bio", scene_alt="A line of text over a research campus on a coastal mesa at dusk", quote="The window is short. <em>The decision should not be made inside it.</em>",
 steps_h="We build the plan around your company’s calendar, not ours.",
 steps=[("A 30-minute first call","What changed, what is coming, and whether we are the right fit. No pitch."),
  ("We read the agreements","Grant types, strikes, expiration dates, acceleration terms, and your company’s insider trading policy."),
  ("We map the company calendar","Blackouts and expected readouts, set next to your vesting and expiration dates."),
  ("You set the rules in advance","Sale and exercise decisions are made in an open window and written down, then revisited on a set rhythm.")],
 story=dict(title="Joe’s 90-day clock", who="Joe is 47 and a vice president of clinical operations.",
  clock=[("Day 0","Joe’s last day at the public company. The post-termination exercise period starts."),("Weeks later","The trial readout his former company has guided to."),("Day 90","Vested options he has not exercised expire."),("Month 3","ISOs exercised after this point are taxed as nonqualified options.")],
  blocks=[("The situation","Joe is leaving a public biotech for a private one. He holds vested ISOs and NSOs, some worth less than their strike price, plus ESPP shares and two old 401(k) accounts. His former company expects a trial readout shortly after his last day."),
   ("Why it was hard","His plan gives him about 90 days after leaving to exercise or lose the options. Exercising before the readout means paying cash and tax for shares that could fall sharply on bad data."),
   ("What we modeled","The cash and tax cost of exercising each grant. The loss he would carry if the readout failed after he exercised. Which ESPP shares to sell first. Whether to combine the old 401(k) accounts."),
   ("What he left with","A dollar limit on what he was willing to put at risk, set before the news. A dated checklist for the 90 days. A consolidated retirement picture. A list of equity terms to ask about in his new offer.")]),
 contact_h="Trading windows are short. <em>Decide before the next one opens.</em>", contact_p="Bring your option summary and your company’s trading calendar. The first call is 30 minutes.",
 reads=["RSU double taxation for biotech executives","Understanding and addressing RSU double taxation"])

TABLE = """<div class="tblwrap"><table class="tbl"><caption>The election Carl was choosing between</caption>
<thead><tr><th></th><th scope="col">Lump sum</th><th scope="col">Monthly income</th></tr></thead><tbody>
<tr><th scope="row">Who carries the investment risk</th><td>You</td><td>The plan</td></tr>
<tr><th scope="row">Income for life</th><td>Depends on returns and spending</td><td>Yes, under the option you elect</td></tr>
<tr><th scope="row">Income for a surviving spouse</th><td>What remains in the account</td><td>Set by the survivor option</td></tr>
<tr><th scope="row">Moves with interest rates before you elect</th><td>Usually</td><td>Usually not</td></tr>
<tr><th scope="row">Can be changed later</th><td>Generally no</td><td>Generally no</td></tr>
</tbody></table></div><p class="note" style="margin-top:12px">A general comparison of the pension election. Your plan’s own terms control.</p>"""

ENGINEERS = dict(key="engineers", file="engineers.html", title="Tidemark Engineers Page",
 search="Draft Tidemark Financial Partners page for engineers with RSUs and a pension: an interactive lump sum against monthly income illustration with adjustable assumptions, the questions engineers bring to a first call, four common gaps, and a hypothetical case study about a one-time pension election.",
 tri=[("Our process","We collect the vesting schedule, the pension estimate with every payment option, the 401(k) statement, and your Social Security record. Then we show you the model, inputs first.","About our process","#process"),
  ("Our specialty","Planning for engineers is a core specialty of this firm: RSUs and stock plans during your career, then the pension, 401(k), and Social Security elections that come with leaving it.","Book a call","#contact"),
  ("Services","Pension election modeling, selling plans for RSUs and company stock, a year-by-year retirement income map, and investment management, with your CPA in the loop.","What often gets missed","#gaps")],
 why_tag="Why engineers in San Diego choose Tidemark", why_h="The elections you make once, and the ones you can revisit.",
 why_p="These are the questions engineers bring to a first call, whether retirement is twenty years out or two. If two or more are yours, you are who this practice is built for.",
 qs=["Lump sum or annuity, and which survivor option leaves my spouse whole?",
  "The plan resets its lump-sum interest rates once a year. Do I retire before the reset or after?",
  "There is company stock in my 401(k) with a low cost basis. Is NUA worth it, or do I roll everything over?",
  "RSUs vest every quarter. Is holding them any different from buying the stock with my bonus?",
  "If I retire at 60, what covers health insurance until Medicare at 65?",
  "There is a voluntary separation offer on the table. What is it worth against two more years of vesting and accrual?"],
 gaps=[("One employer is a single point of failure","Salary, unvested RSUs, company stock in the 401(k), and the pension all depend on the same company. Most people have never added the four together as one exposure.","We total it, show it as a share of your net worth, and set a limit you can defend."),
  ("RSUs are kept by default","Each vest is taxed as wages at that day’s price, usually with a flat 22% withheld. Keeping the shares is the same decision as taking a cash bonus and buying the stock with it. It only feels different because nobody asked.","We write a rule for each vest: what to sell, what to keep, what to reserve for tax."),
  ("The pension estimate is taken at face value","A lump sum is a present value at the plan’s interest rates, and many plans reset those once a year. When rates rise, next year’s lump sum is smaller for the same benefit. The default survivor option is a starting point, not a recommendation.","We model the lump sum against monthly income under each survivor option, and on both sides of the reset date."),
  ("Company stock is rolled over without a second look","Low-basis company stock in a 401(k) may qualify for net unrealized appreciation treatment, where the growth is taxed at capital-gains rates instead of as ordinary income. A routine rollover to an IRA gives that up for good.","We check the basis and run both paths before anything moves.")],
 prompt="Not sure which of these apply to you? Bring your vesting statement or pension estimate to the first call and we will go through them together.",
 scene="eng", scene_alt="A line of text over a long bridge at first light", quote="You would not sign off on a design without seeing the loads. <em>A one-time election deserves the same review.</em>",
 steps_h="Every assumption is on the page where you can argue with it.",
 steps=[("A 30-minute first call","What changed, what is coming, and whether we are the right fit. No pitch."),
  ("We gather the documents","Grant and vesting statements, pension estimates, 401(k) statements, and Social Security records."),
  ("We show the math","Returns, inflation, lifespans, and spending are listed. Change one and see what moves."),
  ("You decide in order","A dated list of what to sell, elect, and claim, written so both spouses can read it.")],
 story=dict(title="Carl’s one-time election", who="Carl is 59 and a senior engineer with 31 years at a large San Diego employer.",
  clock=[("59","Today. Vested RSUs never sold, company stock in the 401(k), a pension estimate in hand."),("62","The earliest retirement date they modeled, and the first year Social Security can start."),("65","Medicare begins. Any earlier date needs a plan for health coverage."),("67","Full retirement age for Social Security. Linda is 65.")],
  blocks=[("The situation","Carl assumed he had to work until 65. His pension offers a lump sum or monthly income with several survivor options. His wife, Linda, is 57. Part of his 401(k) is in company stock, and he holds vested RSUs he has never sold."),
   ("Why it was hard","The pension election is generally permanent. A higher monthly check for Carl could mean less income for Linda if he dies first. Retiring before 65 leaves a gap in health coverage before Medicare."),
   ("What we modeled","Lump sum against monthly income across different lifespans and return assumptions. Linda’s income under each survivor option. Retirement at 62, 63, and 65. How much company stock to sell before he retires."),
   ("What they left with","A pension election both of them could explain. A range of retirement dates, with the assumptions that would need to hold for each. A year-by-year map of where income comes from.")],
  extra=TABLE),
 contact_h="The election is permanent. <em>The modeling should come first.</em>", contact_p="Bring your latest vesting statement or pension estimate. The first call is 30 minutes.",
 reads=["Managing your retirement budget","Optimization tips for your RMDs"])


# ------------------------------------------------------------------ team, advisor pages, process and fees, for advisors
def opener(tag, h1, lede, ctas, side=""):
    return f"""<section class="eh" data-lead>
  <div class="w">
    <div class="stack">
      <p class="tag">{tag}</p>
      <h1 class="d1 two-line">{h1}</h1>
      <p class="lede">{lede}</p>
      <div class="cta-row">{ctas}</div>
    </div>
    {side}
  </div>
</section>
"""

OFFICE = "858.925.8000"
# Roster, titles, credentials and facts are taken from tidemarkfp.com/team. Short text is condensed from each person's published bio.
TEAM = [
 dict(slug="tyler-abney", img="tyler", name="Tyler Abney", creds="CFP®, AIF®", title="Managing Partner", ext="101", book="https://go.oncehub.com/tylerabneycfp",
      focus="Biotech executives and educators",
      line="Tyler leads financial planning at Tidemark. He works with biotech executives and educators, and his specialty is stock option strategy: RSUs, ESPPs, and non-qualified options.",
      works=["Biotech and life science executives","Stock options, RSUs, and ESPPs","Concentrated stock and 10b5-1 plans","Educators with CalSTRS and CalPERS pensions"],
      bio=["Tyler co-founded Tidemark with Josh Stipcich. He completed the CFP® certification program at Boston University and became a branch manager at 25.",
           "He and his wife, Ashley, are San Diego natives raising two sons, Jackson and Hudson."],
      award=True, pages=[("biotech.html","Biotech executives")]),
 dict(slug="josh-stipcich", img="josh", name="Joshua Stipcich", creds="AIF®", title="Chief Operating Officer", ext="102", book="https://go.oncehub.com/JoshuaStipcich",
      focus="Firm strategy and advisor recruiting",
      line="Josh co-founded Tidemark with Tyler Abney. He runs growth strategy, business development, and advisor recruiting.",
      works=["Advisors at a wirehouse, an independent broker-dealer, or another RIA","Advisors who want to grow without giving up independence","Firm operations and growth"],
      bio=["Over more than 15 years, Josh and Tyler have built a platform for advisors: in-house investment management, administrative support, office space, technology, compliance, and marketing.",
           "His view of the business is the firm’s name: a rising tide lifts all boats."],
      pages=[("advisors.html","For advisors")]),
 dict(slug="lisa-aoki", img="lisa", name="Lisa Aoki", creds="CFA®", title="Investment Operations Director", ext="107", book="https://go.oncehub.com/LisaAoki",
      focus="Portfolios, research, and trading",
      line="Lisa manages Tidemark’s portfolios, leads market research and analysis, and executes client trades.",
      works=["Portfolio management","Market research and analysis","Trading"],
      bio=["Lisa joined Tidemark from its internship program after earning her degree in financial planning at San Diego State. She later completed a Master’s in Finance at the University of San Diego. She is a CFA® charterholder and a member of CFA Society San Diego.",
           "Outside of work: fitness, cooking, and time with friends and family."]),
 dict(slug="frank-alvarez", img="frank", name="Frank Alvarez", creds="", title="Financial Consultant", ext="103", book="https://go.oncehub.com/frankalvarez", lic="0K24176",
      focus="Equity compensation and engineers",
      line="Frank works with people paid in equity: RSUs, ISOs, tender offers, and lockups, and the tax dates attached to each. He also plans for engineers approaching retirement.",
      works=["RSUs, ISOs, and the alternative minimum tax","Tender offers and lockups at private companies","Engineers: pensions, 401(k)s, and retirement dates"],
      bio=["Frank likes math and detail, which is why he works with people who want to see the numbers behind a recommendation. He earned his degree in economics at San Diego State and works in English and Spanish.",
           "He volunteers with his church’s ministry for the homeless."],
      pages=[("equity.html","Equity compensation"),("engineers.html","Engineers")]),
 dict(slug="jared-redfield", img="jared", name="Jared Redfield", creds="", title="Financial Consultant", ext="106", book="https://go.oncehub.com/JaredRedfield", lic="4058183",
      focus="Tech employees and new wealth",
      line="Jared works with tech employees and their families, where benefits are complicated and net worth can move quickly.",
      works=["Employer stock plans and stock options","Inheritance and new wealth","Retirement planning"],
      bio=["Jared builds each plan around the person first, then layers in what a tech employer offers: stock plans, options, and benefits. He also helps families through inheritance and retirement.",
           "He is active in the San Diego community he serves."],
      pages=[("equity.html","Equity compensation")]),
 dict(slug="brad-duerks", img="brad", name="Brad Duerks", creds="", title="Financial Consultant", ext="", tel="888.791.0197 ext. 109", book="https://go.oncehub.com/bradduerks", lic="0D34302",
      focus="Families in the Inland Empire",
      line="Brad serves clients in the Inland Empire. He has worked in financial services continuously since 2001.",
      works=["Families and individuals in the Inland Empire","Retirement planning","Investment management"],
      bio=["“I was taught very early on that you can live the life you want to live if you plan for the things you want to do and have.” Brad grew up in Redding and earned his finance degree at San Diego State.",
           "He and his wife, Alicia, have three children. He coaches youth soccer and baseball."]),
 dict(slug="anthony-mclean", img="anthony", name="Anthony McLean", creds="CDFA®, CPFA®", title="Financial Consultant", ext="104", book="https://go.oncehub.com/AnthonyMcLean", lic="0G65930",
      focus="Divorce and major life transitions",
      line="Anthony helps people with the financial questions that come with divorce and other major life transitions.",
      works=["Divorce: before, during mediation or litigation, and after the decree","Major life transitions","Retirement and estate planning"],
      bio=["Anthony went through an amicable divorce that still left financial questions unanswered. He earned the Certified Divorce Financial Analyst® designation so other people would have someone to ask.",
           "He is a San Diego native who came home after Southern Illinois University."]),
 dict(slug="adam-mcmillian", img="adam", name="Adam McMillian", creds="CEPA®", title="Financial Advisor", ext="", book="", 
      focus="Owners of trade businesses",
      line="Adam plans for blue-collar business owners: building, protecting, and eventually handing over the wealth tied up in a trade business.",
      works=["Exit planning for trade and blue-collar businesses","Irregular cash flow","Valuations that depend on the owner"],
      bio=["Before financial planning, Adam worked in the tree and grading industry, so he knows the trades from the job site. He is a Certified Exit Planning Advisor and a 2023 graduate of Greensboro College.",
           "He is a Ravens, Yankees, and Wake Forest fan."]),
 dict(slug="giovanna-leyva", img="giovanna", name="Giovanna Leyva", creds="CFP®", title="Associate Financial Consultant", ext="107", book="https://go.oncehub.com/GiovannaLeyva",
      focus="Planning and client service",
      line="Giovanna builds financial plans and manages key client service matters, so questions get answered and things get done.",
      works=["Retirement planning","Tax-efficient wealth transfer","Investment management"],
      bio=["Giovanna was born and raised in San Diego. She earned her degree in financial services and a certificate in personal financial planning at San Diego State.",
           "Outside of work: family, time outdoors, and fitness."]),
]
STAFF = [("lillie","Lillie Brown","Client Service Associate"),("dylan","Dylan Maiorano","Client Service Associate"),("brionna","Brionna Parker","Client Services Associate and marketing lead")]
FORBES = "Tyler was named to the 2024 Forbes/SHOOK Best-in-State Wealth Advisors list. The ranking, developed by SHOOK Research, is based on in-person and telephone due diligence meetings and an algorithm that includes client retention, industry experience, review of compliance records, firm nominations, assets under management, and revenue generated for the firm. Portfolio performance is not a criterion. Neither Forbes nor SHOOK Research receives a fee in exchange for rankings. Rankings are not a guarantee of future performance and may not represent any one client’s experience."

def full(p): return p["name"] + (", " + p["creds"] if p["creds"] else "")
def first(p): return p["name"].split()[0].replace("Joshua","Josh")
def phone(p): return p.get("tel") or (f'{OFFICE} ext. {p["ext"]}' if p["ext"] else OFFICE)

def faces():
    return '<ul class="faces">' + "".join(f'<li><a href="{p["slug"]}.html"><img src="img/team/{p["img"]}.jpg" alt="" width="600" height="800" loading="lazy"><b>{p["name"]}</b><span>{p["focus"]}</span></a></li>' for p in TEAM) + '</ul>'

def team():
    cards = "".join(f'<li class="member"><a class="pic" href="{p["slug"]}.html" tabindex="-1" aria-hidden="true"><img src="img/team/{p["img"]}.jpg" alt="" width="600" height="800" loading="lazy"></a><div><h3>{full(p)}</h3><p class="tag">{p["title"]}</p><p>{p["focus"]}.</p><a class="more" href="{p["slug"]}.html">About {first(p)}</a></div></li>' for p in TEAM)
    staff = "".join(f'<li class="member"><img src="img/team/{i}.jpg" alt="" width="600" height="800" loading="lazy"><div><h3>{n}</h3><p class="tag">{r}</p></div></li>' for i,n,r in STAFF)
    return head("Tidemark Team Page","Draft team page for Tidemark Financial Partners: the twelve people on the team from the firm's live site, with headshots, titles and credentials, and a short page for each advisor.") + header("team.html") + "<main>" + opener("Our team","Twelve people. <em>Each with a field they know well.</em>","You work with one advisor who knows your kind of situation. Behind that advisor: an in-house investment desk led by a CFA® charterholder, a planning team, and client service staff who answer the phone.",'<a class="btn btn-light" href="#people">Meet the team</a><a class="more" href="process.html">How we work and what it costs</a>') + f"""
<div class="trust"><div class="w"><b>Fee-Only · Fiduciary · Independent</b><span>San Diego and the Central Coast</span><span>Scope and fees in writing before you decide</span></div></div>

<section class="band foam" id="people">
  <div class="w">
    <div class="stack head"><h2 class="d2">Advisors and leadership</h2><p class="lede">Find the person who works with people like you. Each has a short page and a calendar link.</p></div>
    <ul class="members three">{cards}</ul>
  </div>
</section>

<section class="band" id="office">
  <div class="w">
    <div class="stack head"><h2 class="d2">Client service</h2><p class="lede">The people who open accounts, move money when you ask, and make sure a question gets an answer.</p></div>
    <ul class="members three staff">{staff}</ul>
  </div>
</section>

{contact('Not sure who to talk to? <em>Start with one call.</em>', 'Tell us where you work and what changed. We will point you to the advisor who handles it.', 'Book a call')}
</main>
""" + footer()

def advisor_short(p):
    f = first(p)
    book = p["book"] or CONTACT_URL
    side = f'<figure class="portrait"><img src="img/team/{p["img"]}.jpg" alt="{p["name"]}" width="600" height="800"></figure>'
    works = "".join(f"<li>{w}</li>" for w in p["works"])
    links = "".join(f'<a class="more" href="{h}">{t}</a>' for h,t in p.get("pages",[]))
    award = f'<div class="award"><h3 class="d3">Recognition</h3><p class="fine">{FORBES}</p><p class="fine"><b>Before publication:</b> add the date the ranking was issued and the period it covers, and confirm whether any fee was paid to use it.</p></div>' if p.get("award") else ""
    lic = f'<p class="fine">CA Insurance Lic. #{p["lic"]}</p>' if p.get("lic") else ""
    return head(f"Tidemark Advisor Page: {p['name']}", f"Draft advisor page for {full(p)}, {p['title']} at Tidemark Financial Partners: who {f} works with, a short biography, and a link to book a call.") + header("team.html") + "<main>" + opener(f'{p["title"]}, Tidemark Financial Partners', full(p), p["line"], f'<a class="btn btn-light" href="{book}" target="_blank" rel="noopener">Book a call with {f}</a><span class="tel-inline">{phone(p)}</span>', side) + f"""
<section class="band foam">
  <div class="w bio">
    <div class="stack">
      <h2 class="d3">{f} works with</h2>
      <ul class="ticks">{works}</ul>
      {f'<div class="linkrow">{links}</div>' if links else ''}
    </div>
    <div class="stack">
      <h2 class="d3">About {f}</h2>
      {"".join(f'<p class="lede">{b}</p>' for b in p["bio"])}
      {lic}
    </div>
  </div>
  {f'<div class="w">{award}</div>' if award else ''}
</section>

<section class="band tint">
  <div class="w">
    <ul class="tri">
      <li><h2>Fiduciary</h2><p>Tidemark is a fee-only, independent, SEC-registered investment adviser.</p></li>
      <li><h2>Fees in writing</h2><p>Investment management is 0.50% to 1.50% a year, planning included. <a href="process.html#fees">See the fee page</a>.</p></li>
      <li><h2>A team behind {f}</h2><p>In-house portfolio management, planning, and client service. <a href="team.html">Meet the team</a>.</p></li>
    </ul>
  </div>
</section>

{contact(f'Talk with {f}. <em>A first call, no pitch.</em>', 'Bring your questions. You will leave knowing whether we are the right fit.', f'Book a call with {f}', book, phone(p))}
</main>
""" + footer()

# ------------------------------------------------------------------ long advisor page: one template, every advisor
# Sections marked STANDARD are the same on every advisor page. Everything else comes from the advisor's own entry in PAGE.
STARTS = [("“I have never had an advisor.”","We start with what you have, what it is worth, and what has a date on it. No jargon and no assumption that you have done this before."),
          ("“A big firm already pitched me.”","Then you have seen a deck. My first meeting is about your documents, your dates, and your questions. If I am not the right fit, I will say so on the first call."),
          ("“I have been doing it myself.”","A spreadsheet got you this far. The stakes changed. You want decisions modeled, coordinated, and followed through, not a collection of tips.")]
HOW = [("I read the documents first.","Statements, plan rules, agreements, last year’s return. The planning starts there, before anyone talks about a portfolio."),
       ("Tax is looked at before the transaction.","We work through what a decision could cost with your CPA before you act, not after."),
       ("You leave with a calendar.","Deadlines and decisions go on one planning calendar with a regular meeting rhythm."),
       ("The price comes first.","Fees are on this page. Exact scope and fees are provided in writing before you decide whether to engage us."),
       ("A fiduciary, all the time.","Tidemark is a fee-only, independent, SEC-registered investment adviser."),
       ("You work with your advisor.","Backed by Tidemark’s planning, investment, and service team.")]
FIT_YES = ("You want the full decision, not a hot take.",["The decision in front of you is large enough that a mistake would be expensive.","You want decisions modeled, coordinated, and followed through, not a collection of tips.","You are willing to share the full picture and delegate meaningful work.","You think in years and decades, and want your spouse or family included in the plan."])
FIT_NO = ("You want an answer without the context.",["You are looking for market predictions, trades, or a stock picker.","You want someone to validate a decision you have already made.","You are shopping only for the lowest price before defining the problem.","You want advice without sharing the facts the advice depends on."])
PROCESS4 = [("First conversation","Start with what changed","We begin with your goals, priorities, and the decisions in front of you, and explore whether the relationship fits."),
            ("Get organized","See everything in one place","Accounts, agreements, employer benefits, tax returns, insurance, and estate documents become one financial picture."),
            ("Build the plan","Compare the real paths","We evaluate your choices across investments, taxes, risk, cash flow, retirement, and the people who depend on you."),
            ("Ongoing","Do the work and revisit it","We turn the plan into a calendar and keep a regular meeting rhythm, so the next decision finds us already oriented.")]
FIRM_PRICE = [("Flat fee planning","$800 to $10,000","A written plan, priced by complexity.",["A fixed fee, agreed in writing at the start.","You are under no obligation to implement the plan through Tidemark.","Planning fees may be waived for clients with more than $500,000 managed by us."]),
              ("Ongoing wealth management","0.50% to 1.50%","A year, based on size and complexity.",["Planning and portfolio management together, on a regular meeting rhythm.","Portfolios are managed in house by our investment desk.","Your accounts are held in your name at an independent custodian."])]
ROLE = {"tyler-abney":"Co-founder and Managing Partner. Leads financial planning and works with senior executives on stock option strategy.",
        "josh-stipcich":"Co-founder and Chief Operating Officer. Oversees operations, processes, and the onboarding of new advisors.",
        "lisa-aoki":"Investment Operations Director and our in-house CFA® charterholder. Runs portfolios, research, and trading."}

PAGE = {
 "frank-alvarez": dict(photo="img/frank.jpg", call="Start with a 30-minute call",
   h1="Your equity changed the numbers. <em>Now the decisions matter.</em>",
   lede="Much of my work today is with current and former employees of SpaceX, Tesla, and Anduril. They are paid in equity and they do not have time to decode it. That is my job: concentrated stock, private-company shares, tender offers, lockups, and life after liquidity.",
   creds=["San Diego, in person or virtual","English and Spanish"],
   press="Recently quoted in The New York Times and Bloomberg on the decisions SpaceX employees face.",
   triggers=["Your equity is now worth more than everything else you own combined.","A tender offer, an IPO, a lockup expiration, or your next vest has put a date on the decision.","Your CPA, your spouse, and your brokerage account are each working from a different number."],
   starts=[("“I have never had an advisor.”","Until the equity, there was no reason to. We start with what you have, what it is worth, and what has a date on it. No jargon and no assumption that you have done this before."),
           ("“A big firm already pitched me.”","Then you have seen a deck. My first meeting is about your grant agreements, your dates, and your tax bill. If I am not the right fit, I will say so on the first call."),
           STARTS[2]],
   who_h="Two financial turning points. <em>One coordinated plan.</em>",
   who_lede="Equity compensation is the work I lead with. Retirement planning for engineers is a longstanding part of the practice I continue to serve.",
   primary=("Equity-compensated professionals at high-growth companies","For people whose grants, company stock, and upcoming liquidity decisions have become too consequential to manage one transaction at a time."),
   stages=[("Still private","Double-trigger RSUs, options with an expiration date, and a tender offer with a deadline on how much to sell.",["Option exercise","AMT","Tender offer"]),
           ("Going public","Years of RSUs settle at once, the tax withheld may fall well short of the tax owed, and the lockup decides when you can act.",["IPO","RSU settlement","Lockup"]),
           ("Already public","A vest every quarter, a trading window that opens and closes, and one stock that has become most of your net worth.",["Quarterly vest","Trading window","Concentration"])],
   who_note="Most of this work today is with current and former SpaceX, Tesla, and Anduril employees. The same questions now come from people at Anthropic and OpenAI, and the planning starts the same way: read the plan documents first.",
   second=("Engineers nearing or living in retirement","For families moving from accumulation to income who want every major election to support the life they built.",["Pension and retirement-date decisions","401(k) rollover coordination","Social Security and income planning","A plan both spouses can understand"]),
   lab=True,
   how=[("I read the plan documents first.","Grant agreements, plan rules, tender terms. The planning starts there, before anyone talks about a portfolio."),
        ("The tax is looked at before the transaction.","What an exercise could mean for AMT. What a vest leaves unpaid. What the lockup allows. Worked through with your CPA before you act."),
        ("You leave with a calendar.","Windows, deadlines, and vests become a planning calendar and a regular meeting rhythm, so the next window finds us already oriented."),
        ("A focused client list.","I keep it intentionally focused. This work depends on knowing your situation cold."),
        ("The price comes first.","The minimums are on this page. Exact scope and fees are provided in writing before you decide whether to engage us."),
        ("You work with your advisor.","Backed by the team below. In English or Spanish, in person or virtual.")],
   support=[("brionna","Brionna Parker","Executive assistant. Scheduling, paperwork, and making sure nothing we agreed on is left floating.")],
   price=[("Flat fee planning","$10,000","Minimum planning engagement.",["A fixed fee, agreed in writing at the start.","Built around a decision: an exercise, a tender, an IPO year, a lockup.","You are under no obligation to implement the plan through Tidemark."]),
          ("Ongoing wealth management","$1M","Starts at $1 million.",["The fee is a percentage of assets under management and decreases as assets grow.","Planning and portfolio management together, on a regular meeting rhythm.","Your accounts are held in your name at an independent custodian."])],
   price_lede="These are the two typical entry points to work with me. Exact scope and fees are provided in writing before you decide whether to engage us.",
   cost_answer="There are two typical entry points. Flat fee planning has a $10,000 minimum engagement. Ongoing wealth management starts at $1 million, and the fee is a percentage of assets under management that decreases as assets grow. Exact scope and fees are provided in writing before you decide whether to engage us.",
   fit_lede="I keep my client list intentionally focused. This work depends on knowing your situation cold. It is not about dropping in for a transaction and disappearing after the deadline.",
   quote="Nobody I work with needs their company explained to them. <em>They need someone who has read the equity plan.</em>", scene="launch",
   about_h="The numbers matter because the life behind them matters more.",
   about=["I have always gravitated toward people who value facts, want to understand the tradeoffs, and do not need financial advice wrapped in theater. That made engineers a natural fit early in my career and led directly to the concentrated-stock and equity-compensation work I do today.",
          "I am a husband to Melisa and dad to James. Becoming a father changed the way I think about wealth: less as a score, and more as time, flexibility, and the ability to care for the people you love.",
          "Outside the office, I am usually cooking, traveling with my family, or planning the next trip to Italy."],
   facts=[("Education","Economics, San Diego State University"),("Languages","English and Spanish"),("Home base","San Diego, California")],
   press_h="Perspective shaped by the work, not the headline.",
   press_p="Frank was recently quoted in The New York Times and Bloomberg on his work with SpaceX employees: sudden wealth, concentration, and life after liquidity. His commentary has also appeared in Yahoo Finance.",
   outlets=["Bloomberg","The New York Times","Yahoo Finance"],
   faq=[("A large firm already pitched me. How is this different?","I can only speak to how I work. I keep my client list intentionally focused, and the planning starts by reading your plan documents. The minimums are on this page, and exact scope and fees are in writing before you decide."),
        ("I do not work at SpaceX, Tesla, or Anduril. Does this still apply to me?","Often, yes. The same questions now come from people at Anthropic and OpenAI, and the planning starts the same way: read the plan documents first.")],
   where="No. I am based in San Diego and meet in person or virtually, in English or Spanish.",
   close=("Planning works best <em>before the deadline.</em>","Tell me what is coming up: a vest, a tender, a lockup date. We will use the first conversation to decide whether there is a real fit and what the next decision needs from us."),
   nonaff="SpaceX, Tesla, Anduril, Anthropic, OpenAI, Bloomberg, The New York Times, Yahoo Finance"),

 "tyler-abney": dict(
   h1="Your options came with a calendar. <em>Plan around it.</em>",
   lede="I work with biotech and life science executives in San Diego: stock options, RSUs, ESPPs, blackout windows, and 10b5-1 plans. I also plan for educators with CalSTRS and CalPERS pensions.",
   creds=["San Diego, in person or virtual"],
   triggers=["A grant is about to expire, or you are changing companies.","A readout, a merger, or a blackout window has put a date on the decision.","One company’s stock has become most of your net worth."],
   who_h="Executives paid in equity. <em>Educators paid in pensions.</em>",
   who_lede="Both come with rules most advisors never read. I have spent my career reading them.",
   primary=("Biotech and life science executives","Highly compensated people with equity ownership, concentrated or restricted stock, deferred compensation, and trading restrictions."),
   stages=[("Options and grants","What to exercise, when, and what it costs in cash and tax.",["NQSOs","RSUs","ESPP"]),
           ("Windows and plans","Blackouts decide when you can act. A 10b5-1 plan lets sales continue through them.",["Blackout windows","10b5-1"]),
           ("Concentration","When one stock is most of your net worth, the plan is how you bring that down on purpose.",["Concentrated stock","Deferred compensation"])],
   second=("Educators","For teachers and professors planning a retirement built on a pension.",["CalSTRS and CalPERS","403(b) plans","Social Security claiming strategy"]),
   lab=True,
   about_h="A planner first. A managing partner second.",
   about=["I co-founded Tidemark with Josh Stipcich, and I still lead financial planning for the firm. I completed the CFP® certification program at Boston University and became a branch manager at 25.",
          "My wife, Ashley, and I are San Diego natives raising two sons, Jackson and Hudson."],
   facts=[("Credentials","CFP®, AIF®"),("Education","CFP® program, Boston University"),("Home base","San Diego, California")],
   where="No. I am based in San Diego and meet in person or virtually."),

 "jared-redfield": dict(
   h1="Your net worth can change in a quarter. <em>Your plan should keep up.</em>",
   lede="I work with tech employees and their families in San Diego: complicated benefits, wealth that builds quickly, and big swings in net worth. I also help families through inheritance, new wealth, and retirement.",
   creds=["San Diego, in person or virtual"],
   triggers=["Your employer stock has become a large part of what you own.","An inheritance or a liquidity event arrived all at once.","Retirement has gone from an idea to a date."],
   who_h="Tech employees. <em>And families in transition.</em>",
   who_lede="The plan starts with you, then adds what your employer offers.",
   primary=("Tech employees and their families","Fast-paced work, complicated benefits, and little time to give either the attention they need."),
   ticks=["Employer stock plans and stock options","Investment management and tax-efficient strategies","College funding and life insurance planning","Estate planning coordination"],
   second=("Families in transition","Life events that need careful planning and experienced guidance.",["Inheritance","New wealth","Retirement"]),
   lab=True,
   about_h="No stone left unturned.",
   about=["I tie the fundamentals of planning around one person to the strategies available to tech employees, and I am active in the San Diego community I serve."],
   facts=[("Focus","Tech employees and families"),("Home base","San Diego, California")],
   where="No. I am based in San Diego and meet in person or virtually."),

 "brad-duerks": dict(
   h1="Plan for the life you want. <em>Then live it.</em>",
   lede="I work with families and individuals in the Inland Empire. I have been in financial services continuously since 2001.",
   creds=["Inland Empire, in person or virtual"],
   triggers=["Retirement is close enough to need real numbers.","You want one plan for the whole family, not a drawer of statements.","You would rather sit down with someone nearby."],
   who_h="Families in the Inland Empire.",
   who_lede="A plan for the things you want to do and have, and someone to keep it on track.",
   primary=("Families and individuals","People who want their retirement, investments, and family goals in one plan."),
   ticks=["Retirement planning","Investment management","Planning for the whole family"],
   about_h="“You can live the life you want to live if you plan for it.”",
   about=["I was fortunate to grow up in a family that made financial planning and fiscal responsibility a top priority. I grew up in Redding and earned my finance degree at San Diego State.",
          "My wife, Alicia, and I have three children. I coach youth soccer and baseball."],
   facts=[("Education","Finance, San Diego State University"),("In financial services since","2001"),("Home base","Inland Empire, California")],
   where="No. I am based in the Inland Empire and meet in person or virtually."),

 "anthony-mclean": dict(
   h1="Divorce raises financial questions. <em>Get them answered.</em>",
   lede="I help people with the money side of divorce and other major life transitions. I am a Certified Divorce Financial Analyst®, and I have been through it myself.",
   creds=["San Diego, in person or virtual"],
   triggers=["You are considering divorce, or in the middle of one.","You need to understand a settlement before you sign it.","The decree is final, and now everything is in your name."],
   who_h="Through the whole process. <em>Not just the settlement.</em>",
   who_lede="Money questions get harder during a divorce. I work with you at every stage.",
   primary=("People going through divorce","Clear numbers when the stress is highest, so the decisions you make hold up years later."),
   stages=[("Before","What you have, what it is worth, and what the options could mean for you.",["Pre-divorce"]),
           ("During","Financial analysis to support you through mediation or litigation.",["Mediation","Litigation"]),
           ("After","Putting the decree into effect and building a plan around your new picture.",["Post-decree"])],
   second=("Other major life transitions","The same planning, applied to the other big changes.",["Retirement","Estate planning","Cash management"]),
   about_h="I learned this the personal way.",
   about=["My own divorce was amicable, and it still left financial questions nobody answered. I committed to being that resource for other people and earned the Certified Divorce Financial Analyst® designation.",
          "I am a San Diego native and came home after attending Southern Illinois University."],
   facts=[("Credentials","CDFA®, CPFA®"),("Home base","San Diego, California")],
   extra_fine="Tidemark does not provide legal advice. Your attorney remains your attorney, and we coordinate the financial analysis with them.",
   where="No. I am based in San Diego and meet in person or virtually."),

 "adam-mcmillian": dict(
   h1="Most of your wealth is in the business. <em>Plan how it comes out.</em>",
   lede="I work with owners of trade and blue-collar businesses: building, protecting, and eventually handing over the wealth tied up in the company. Before financial planning, I worked in the tree and grading industry.",
   creds=["San Diego, in person or virtual"],
   triggers=["You are thinking about selling the business or handing it over.","Cash flow is irregular, and planning around it is hard.","The business depends on you being there every day."],
   who_h="Built with your hands. <em>Planned on paper.</em>",
   who_lede="Trade businesses have their own financial problems. I know them from the job site.",
   primary=("Owners of trade and blue-collar businesses","Comprehensive planning and exit strategy for people whose net worth is the company."),
   stages=[("Build","Plan around irregular cash flow so the business and the household both work.",["Cash flow"]),
           ("Protect","Reduce how much the value of the company depends on you.",["Owner dependence","Valuation"]),
           ("Transition","Decide how and when the wealth in the business becomes wealth outside it.",["Exit planning"])],
   about_h="I have stood in your boots.",
   about=["I worked in the tree and grading industry before I became a planner, so I know the trades and the people who run them. I am a Certified Exit Planning Advisor and a 2023 graduate of Greensboro College.",
          "Outside the office I follow the Ravens, the Yankees, and Wake Forest."],
   facts=[("Credential","CEPA®"),("Education","Greensboro College")],
   where="No. I meet in person or virtually."),

 "giovanna-leyva": dict(
   h1="A milestone is coming. <em>Be ready for it.</em>",
   lede="I help clients prepare for major financial milestones: retirement, passing wealth on tax-efficiently, and managing investments along the way.",
   creds=["San Diego, in person or virtual"],
   triggers=["Retirement is getting close.","You want to pass wealth on without losing more than necessary to tax.","Your accounts have never been looked at as one picture."],
   who_h="Plans built on trust. <em>And followed through.</em>",
   who_lede="I am both a planner and the person who manages key client service matters, so what we decide gets done.",
   primary=("Individuals and families planning ahead","Comprehensive financial planning and wealth management, tailored to you."),
   ticks=["Retirement planning","Tax-efficient wealth transfer","Investment management"],
   about_h="Born and raised in San Diego.",
   about=["I earned my degree in financial services and a certificate in personal financial planning at San Diego State, and I have wanted to better my community since I was young.",
          "Outside of work: time with the people I love, time outdoors, and fitness."],
   facts=[("Credential","CFP®"),("Education","San Diego State University"),("Home base","San Diego, California")],
   where="No. I am based in San Diego and meet in person or virtually."),
}

def advisor_long(p):
    d = PAGE[p["slug"]]; f = first(p); book = p["book"] or CONTACT_URL; own = "starts" in d
    call = d.get("call", f"Book a call with {f}")
    nav = [("#who","Who I help"),("#how","How I work"),("#team","My team"),("#pricing","Pricing"),("#about","About"),("#questions","Questions")]
    photo = d.get("photo", f'img/team/{p["img"]}.jpg')
    creds = "".join(f"<span>{c}</span>" for c in d["creds"])
    trig = "".join(f'<li><p>{t}</p></li>' for t in d["triggers"])
    starts = "".join(f'<article><h3>{h}</h3><p>{t}</p></article>' for h,t in d.get("starts", STARTS))
    if "stages" in d:
        main = '<div class="stages" data-prog="draw" data-steps=".stage">' + "".join(f'<div class="stage"><h4>{h}</h4><p>{t}</p><div class="chips">{"".join(f"<span>{c}</span>" for c in ch)}</div></div>' for h,t,ch in d["stages"]) + '</div>'
    else:
        main = '<ul class="ticks">' + "".join(f"<li>{t}</li>" for t in d["ticks"]) + '</ul>'
    sec = d.get("second")
    aside = f'<div class="stack aside"><h3 class="d3">{sec[0]}</h3><p>{sec[1]}</p><ul class="ticks">{"".join(f"<li>{t}</li>" for t in sec[2])}</ul></div>' if sec else ""
    who_note = f'<p class="note" style="max-width:74ch">{d["who_note"]}</p>' if d.get("who_note") else ""
    lab = f"""<section class="band lab" id="numbers">
  <div class="w">
    <div class="stack head"><h2 class="d2">The tax bill can be set before you sell a single share.</h2><p class="lede">These are the first two things we check when an exercise or a vest has a date on it. Move the inputs to see your own order of magnitude.</p></div>
    {open(os.path.join(ROOT,"tools","equity_lab.html")).read()}
  </div>
</section>
""" if d.get("lab") else ""
    how = "".join(f'<li><h3>{h}</h3><p>{t}</p></li>' for h,t in d.get("how", HOW))
    people = [(q["img"], full(q), ROLE[q["slug"]], q["slug"]+".html") for q in TEAM if q["slug"] in ROLE and q["slug"] != p["slug"]]
    people = [(i, n, r, "") for i,n,r in d.get("support", [])] + sorted(people, key=lambda x: x[0] != "lisa")
    crew = "".join(f'<li><img src="img/team/{i}.jpg" alt="" width="600" height="800" loading="lazy"><div><h3>{n}</h3><p>{r}</p></div></li>' for i,n,r,_ in people)
    service = "" if d.get("support") else '<p class="note" style="margin-top:28px">Day to day, our client service team (Lillie Brown, Dylan Maiorano, and Brionna Parker) opens accounts, moves money when you ask, and makes sure a question gets an answer.</p>'
    steps = "".join(f'<li><span class="tag">{t}</span><h3 class="d3">{h}</h3><p>{x}</p></li>' for t,h,x in PROCESS4)
    plans = "".join(f'<div class="plan"><span class="tag">{t}</span><p class="fig{" long" if len(fig) > 7 else ""}">{fig}</p><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul></div>' for t,fig,h,li in d.get("price", FIRM_PRICE))
    price_lede = d.get("price_lede", "These are Tidemark’s published fees. Exact scope and fees are provided in writing before you decide whether to engage us.")
    cost = d.get("cost_answer", "Flat fee planning runs from $800 to $10,000 depending on complexity. Ongoing wealth management is 0.50% to 1.50% of assets a year and includes planning. Exact scope and fees are provided in writing before you decide whether to engage us.")
    fy = "".join(f"<li>{x}</li>" for x in FIT_YES[1]); fn = "".join(f"<li>{x}</li>" for x in FIT_NO[1])
    scene = f"""<section class="scene" data-prog aria-label="A word from {f}">
  <div class="plane sky" aria-hidden="true"><img src="img/{d["scene"]}-back.jpg" alt="" width="2400" height="1350"></div>
  <div class="plane shade" aria-hidden="true"></div>
  <div class="plane q"><div class="w"><blockquote class="quote">“{d["quote"]}”</blockquote><p class="by">{p["name"]}</p></div></div>
  <div class="plane land" aria-hidden="true"><img src="img/{d["scene"]}-fore.webp" alt="" width="2400" height="1350"></div>
</section>
""" if d.get("quote") else ""
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k,v in d["facts"])
    lic = f'<p class="fine">CA Insurance Lic. #{p["lic"]}</p>' if p.get("lic") else ""
    award = f'<div class="award"><h3 class="d3">Recognition</h3><p class="fine">{FORBES}</p><p class="fine"><b>Before publication:</b> add the date the ranking was issued and the period it covers, and confirm whether any fee was paid to use it.</p></div>' if p.get("award") else ""
    xfine = f'<p class="fine">{d["extra_fine"]}</p>' if d.get("extra_fine") else ""
    press = f"""<section class="band foam" id="press">
  <div class="w about">
    <div class="stack"><h2 class="d2">{d["press_h"]}</h2><p>{d["press_p"]}</p><p class="note">Media appearances are not endorsements of advisory services.</p></div>
    <ul class="outlets">{"".join(f"<li>{o}</li>" for o in d["outlets"])}</ul>
  </div>
</section>
""" if d.get("outlets") else ""
    qa = [("I have never worked with an advisor. Where do we start?","With a first call. Tell me what is coming up. If we work together, the next step is getting your accounts, documents, tax returns, and benefits into one financial picture."),
          ("What does it cost to work with you?", cost)] + d.get("faq", []) + [
          ("Will you work with my CPA?","Yes. Part of the job is getting your CPA, your spouse, and your accounts working from the same number. Tidemark does not provide tax or legal advice, so your CPA and attorney stay in their roles and we coordinate the plan with them."),
          ("Who manages my investments?","Tidemark’s own investment desk, led by Lisa Aoki, CFA®. Your accounts are held in your name at an independent custodian."),
          ("Do I need to be nearby?", d["where"])]
    faq = "".join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(qa))
    ch, cs = d.get("close", (f"Start with a conversation. <em>No pitch.</em>", "Tell me what is coming up. We will use the first conversation to decide whether there is a real fit and what the next decision needs from us."))
    draft = "" if own else f'<p class="fine"><b>Draft note:</b> this page is built on the same template as Frank Alvarez’s. The headline, the three situations, and the “who I help” text were written from {f}’s published bio and need {f}’s review. The starting points, the fit lists, and the questions are the firm’s standard text until {f} replaces them through the advisor questionnaire.</p>'
    side = f'<figure class="portrait"><img src="{photo}" alt="{p["name"]}" width="600" height="800"><figcaption><b>{full(p)}</b>{p["title"]}</figcaption></figure>'
    nonaff = f'<p>{p["name"]} and Tidemark Financial Partners are independent of and are not affiliated with, sponsored by, or endorsed by {d["nonaff"]}, or any other company or publication referenced on this page.</p>' if d.get("nonaff") else ""
    return head(f"Tidemark Advisor Page: {p['name']}", f"Draft advisor page for {full(p)}, {p['title']} at Tidemark Financial Partners: who {f} helps, how {f} works, the team behind {f}, pricing, fit, and how to book a first call.") + header("", nav, book) + f"""<main>
<section class="eh card" data-lead>
  <div class="w">
    <div class="stack">
      <p class="tag">{full(p)}, Tidemark Financial Partners</p>
      <h1 class="d1 two-line">{d["h1"]}</h1>
      <p class="lede">{d["lede"]}</p>
      <div class="cta-row"><a class="btn btn-light" href="{book}" target="_blank" rel="noopener">{call}</a><a class="more" href="#how">How I work</a></div>
      <p class="creds"><b>Fee-Only · Fiduciary · Independent</b>{creds}</p>
      {f'<p class="note">{d["press"]} <a href="#press">See the coverage</a></p>' if d.get("press") else ''}
    </div>
    {side}
  </div>
  <div class="w"><p class="tag trig-h">This usually starts when</p><ul class="triggers">{trig}</ul></div>
</section>

<section class="band" id="starting">
  <div class="w">
    <div class="stack head"><h2 class="d2">Many people who call me have never done this before.</h2></div>
    <div class="starts">{starts}</div>
  </div>
</section>

<section class="band foam" id="who">
  <div class="w">
    <div class="stack head"><p class="tag">Who I help</p><h2 class="d2 two-line">{d["who_h"]}</h2><p class="lede">{d["who_lede"]}</p></div>
    <div class="two{'' if sec else ' solo'}">
      <div class="stack" style="gap:26px"><h3 class="d3 big3">{d["primary"][0]}</h3><p>{d["primary"][1]}</p>{main}{who_note}</div>
      {aside}
    </div>
    {xfine}
  </div>
</section>

{lab}<section class="band on-dark" id="how">
  <div class="w">
    <div class="stack head"><p class="tag">How I work</p><h2 class="d2">What you should expect from me.</h2></div>
    <ul class="diff">{how}</ul>
  </div>
</section>

<section class="band" id="team">
  <div class="w">
    <div class="stack head"><p class="tag">My team</p><h2 class="d2 two-line">You hire one advisor. <em>You get the whole team.</em></h2><p class="lede">Your portfolio is managed in house by a CFA® charterholder, not sent out. The firm’s founders are down the hall.</p></div>
    <ul class="crew">{crew}</ul>
    {service}
  </div>
</section>

<section class="band foam" id="process">
  <div class="w">
    <div class="stack head"><p class="tag">The client experience</p><h2 class="d2 two-line">You bring the context. <em>We build the decision map.</em></h2></div>
    <ol class="steps" data-prog="draw" data-steps="li">{steps}</ol>
  </div>
</section>

<section class="band price" id="pricing">
  <div class="w">
    <div class="stack head"><p class="tag">Pricing</p><h2 class="d2">Know the threshold before you make the call.</h2><p class="lede">{price_lede}</p></div>
    <div class="plans">{plans}</div>
    <ul class="plain"><li><b>In writing, first.</b>You see the scope and the fee before you decide.</li><li><b>No performance fees.</b>Tidemark does not charge fees based on investment performance.</li><li><b>Other costs are separate.</b>Custodians and funds charge their own fees, such as transaction fees and fund expenses.</li></ul>
  </div>
</section>

<section class="band" id="fit">
  <div class="w">
    <div class="stack head"><p class="tag">The honest filter</p><h2 class="d2">Selective by design.</h2><p class="lede">{d.get("fit_lede","This work depends on knowing your situation well. It is not about dropping in for a transaction and disappearing afterward.")}</p></div>
    <div class="fit-grid">
      <div class="fit"><p class="tag">Likely a strong fit</p><h3 class="d3">{FIT_YES[0]}</h3><ul>{fy}</ul></div>
      <div class="fit no"><p class="tag">Probably not the right fit</p><h3 class="d3">{FIT_NO[0]}</h3><ul>{fn}</ul></div>
    </div>
    <p class="note" style="margin-top:36px">If I am not the right fit, I will say so on the first call. I will point you in a better direction when I can.</p>
  </div>
</section>

{scene}<section class="band foam" id="about">
  <div class="w">
    <div class="about"><div class="stack"><p class="tag">About {f}</p><h2 class="d2">{d["about_h"]}</h2></div><div class="stack">{"".join(f"<p>{x}</p>" for x in d["about"])}{lic}</div></div>
    <dl class="facts">{facts}</dl>
    {award}
  </div>
</section>

{press}<section class="band" id="questions">
  <div class="w faq-grid">
    <div class="stack"><p class="tag">Before the first call</p><h2 class="d2">Questions people ask first.</h2></div>
    <div>{faq}{draft}</div>
  </div>
</section>

{contact(ch, cs, call, book, phone(p))}
</main>
""" + footer(nonaff)

STEPS6 = [("Meet and greet","Meet your specialist and tell us what is going on."),("Explore","What matters to you, what your life will look like, and what it will take to pay for it."),("Get organized","We gather the documents: grant agreements, statements, plan documents, tax returns."),("Analyze","Behind the scenes, our team reviews what you have, the risks you carry, and a strategy for your goals."),("Implement","We present the plan and answer every question. When you are comfortable, we put it into effect."),("Monitor","Markets and lives change. We review on a set schedule and adjust.")]
ASKS = [("Are you a fiduciary all the time?","Yes. Tidemark is a fee-only, independent registered investment adviser."),
        ("How are you paid?","By the fees on this page, agreed in writing before you start. The details are in our Form ADV Part 2A."),
        ("Who holds my money?","A third-party custodian. Tidemark never takes possession of client funds or securities."),
        ("Who manages the portfolio?","Our own investment desk, led by Lisa Aoki, CFA®. Portfolios, research, and trading are done in house."),
        ("Have you seen my situation before?","Our advisors are organized by profession, so you talk to the person who handles compensation like yours."),
        ("What is your record?","It is public. Look up Tidemark, CRD 327611, at adviserinfo.sec.gov.")]

def process():
    steps = "".join(f'<li><h3 class="d3">{t}</h3><p>{d}</p></li>' for t,d in STEPS6)
    asks = "".join(f'<div><dt>{q}</dt><dd>{a}</dd></div>' for q,a in ASKS)
    return head("Tidemark Process and Fees Page","Draft process and fees page for Tidemark Financial Partners: the six-step Tidemark Process, the published fee ranges for financial planning and investment management, and six questions to ask any advisor with Tidemark's answers.") + header("process.html") + "<main>" + opener("How we work and what it costs","Six steps, written down. <em>Fees you can read before you call.</em>","You should not have to book a meeting to find out what an advisor charges. Ours are on this page.",'<a class="btn btn-light" href="#fees">See the fees</a><a class="more" href="#steps">See the six steps</a>') + f"""
<div class="trust"><div class="w"><b>Fee-Only · Fiduciary · Independent</b><span>Scope and fees in writing before you decide</span></div></div>

<section class="band foam" id="fees">
  <div class="w">
    <div class="stack head"><h2 class="d2 two-line">Two ways to work with us. <em>Both priced in the open.</em></h2></div>
    <div class="gaps fees">
      <article class="gap"><h3>Investment management</h3><p class="price">0.50% to 1.50% <small>a year</small></p><p>Based on the size and complexity of what we manage. Ongoing financial planning is included, along with your equity compensation, tax, and retirement planning.</p></article>
      <article class="gap"><h3>Financial planning only</h3><p class="price">$800 to $10,000 <small>flat fee</small></p><p>A written plan, with no requirement to move your investments. An estate planning service is $2,000. Planning fees may be waived for clients with more than $500,000 managed by us.</p></article>
    </div>
    <p class="fine">Fee ranges are those published on tidemarkfp.com. Your fee is set in your client agreement. Under our Form ADV Part 2A, Item 5, asset-based fees do not exceed 2.00% a year, are billed quarterly in advance, and are negotiable. You also pay costs charged by others, such as custodial and transaction fees and the internal expenses of mutual funds and ETFs. Some Tidemark advisors are licensed insurance agents and receive commissions on insurance they sell, which is a conflict of interest; you are never obligated to buy insurance through us. Tidemark does not charge performance-based fees.</p>
  </div>
</section>

<section class="band" id="steps">
  <div class="w">
    <div class="stack head"><h2 class="d2">The Tidemark Process</h2><p class="lede">Six steps, the same for every client, so that every part of your financial life ends up in one plan.</p></div>
    <ol class="steps six" data-prog="draw" data-steps="li">{steps}</ol>
  </div>
</section>

<section class="band tint" id="ask">
  <div class="w">
    <div class="stack head"><h2 class="d2 two-line">Six questions to ask any advisor. <em>And our answers.</em></h2></div>
    <dl class="asks">{asks}</dl>
    <p class="fine">Registration with the SEC does not imply a certain level of skill or training.</p>
  </div>
</section>

{contact('Step one is a conversation. <em>It costs nothing.</em>', 'A first call with the advisor who handles situations like yours.', 'Book a call')}
</main>
""" + footer()

def for_advisors():
    side = '<ul class="facts-card"><li><b>In-house investment management</b>A CFA® charterholder runs portfolios, research, and trading</li><li><b>Compliance and marketing</b>Handled by the firm, with your own page on this site</li><li><b>Office space and technology</b>San Diego and the Central Coast</li><li><b>Independence</b>Scale without giving it up</li></ul>'
    return head("Tidemark For Advisors Page","Draft For advisors page for Tidemark Financial Partners, for advisors considering joining from a wirehouse, independent broker-dealer or another RIA: what the firm provides, the advisor page each person gets, and how to start a confidential conversation with Josh Stipcich.") + header("advisors.html") + "<main>" + opener("For advisors","Build smarter. <em>Not alone.</em>","Over more than 15 years we have built a platform for advisors who want to scale without giving up independence. Whether you are at a wirehouse, an independent broker-dealer, or another RIA, this page is for you.",'<a class="btn btn-light" href="https://go.oncehub.com/JoshuaStipcich" target="_blank" rel="noopener">Talk with Josh, confidentially</a><a class="more" href="#platform">See what the firm handles</a>', side) + f"""
<div class="trust"><div class="w"><b>Fee-Only · Fiduciary · Independent</b><span>Registration does not imply a certain level of skill or training.</span></div></div>

<section class="band" id="platform"><div class="w">
  <div class="stack head"><h2 class="d2 two-line">You bring the client relationships. <em>We carry the rest.</em></h2></div>
  <div class="gaps">
    <article class="gap"><h3>In-house investment management</h3><p>Portfolios, research, and trading are run by our investment desk, so your week is spent with clients.</p></article>
    <article class="gap"><h3>Administrative support</h3><p>Account opening, money movement, and client service follow one office process, with people who do it every day.</p></article>
    <article class="gap"><h3>Compliance and marketing</h3><p>Compliance reviews what you publish before it goes out. Marketing builds around your specialty, including your own page on this site.</p></article>
    <article class="gap"><h3>Office space and technology</h3><p>A desk in San Diego or on the Central Coast, and the planning, CRM, and reporting tools already set up.</p></article>
  </div>
</div></section>

<section class="band foam" id="page"><div class="w about">
  <div class="stack"><h2 class="d2 two-line">A specialty, a short page, <em>and your own calendar link.</em></h2><p class="lede">Clients find us by profession: equity compensation, biotech, engineering. Each advisor has a short page that says who they work with, and a button that books straight onto their calendar.</p><div class="cta-row"><a class="btn btn-ink" href="team.html">See the team’s pages</a></div></div>
  <div class="stack"><p class="lede"><em>“A rising tide lifts all boats.”</em></p><p>Josh Stipcich, Chief Operating Officer, runs advisor recruiting. Compensation, transition terms, and what happens to your existing clients depend on your practice, so those are answered in conversation, not on a web page.</p><a class="more" href="josh-stipcich.html">About Josh</a></div>
</div></section>

{contact('Thinking about where your practice belongs next? <em>Start with a quiet conversation.</em>', 'Conversations are confidential.', 'Talk with Josh', "https://go.oncehub.com/JoshuaStipcich", OFFICE + " ext. 102")}
</main>
""" + footer('<p>This page is not an offer of employment. Terms are set out in a written agreement.</p>')

if __name__ == "__main__":
    out = {"index.html": home()}
    b = out["index.html"]; i = b.index('<div class="hero-track"'); j = b.index('<div class="press">')
    out["home-b.html"] = (b[:i] + open(os.path.join(ROOT, "tools", "decon.html")).read() + b[j:]).replace("<title>Tidemark Home and Profession Pages</title>", "<title>Tidemark Home Option B</title>")
    out["home-c.html"] = (b[:i] + open(os.path.join(ROOT, "tools", "film.html")).read() + b[j:]).replace("<title>Tidemark Home and Profession Pages</title>", "<title>Tidemark Home Option C</title>")
    for p in (EQUITY, BIOTECH, ENGINEERS): out[p["file"]] = page(p)
    out["team.html"] = team(); out["process.html"] = process(); out["advisors.html"] = for_advisors()
    for p in TEAM: out[p["slug"] + ".html"] = advisor_long(p) if p["slug"] in PAGE else advisor_short(p)
    for name, text in out.items():
        open(os.path.join(ROOT, name), "w").write(text)
        print(name, len(text))
