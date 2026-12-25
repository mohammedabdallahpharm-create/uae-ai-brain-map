#!/usr/bin/env python3
import json,pathlib
from collections import Counter
# Microscope v1, Mohammed approved 26 Dec 2026, Claude structure.
# One depth at a time. Lens switch changes lit links only, layout still.
# Reality only from America_Data / China_UAE_Data 24 Dec 2026.
DEPTHS=[
 ("AI infrastructure","The UAE stage under two lenses. Switch the lens: the layout stays, the documented links change."),
 ("Financial institutions","Banks, payments and capital markets — the whole sector insurance sits inside."),
 ("Insurance","All lines together, before health is separated out."),
 ("Health insurance","Regulators, e-claims platforms, payers, TPAs and providers."),
 ("The human","One person with a health policy, and the reviewer who can override the AI."),
]
# id,name,depth(1-5),layer,one sentence
N=[
 ("g42","G42 / Core42",1,"UAE operating stack","UAE AI group; Core42 sovereign cloud."),
 ("khazna","Khazna / Stargate UAE",1,"Data centres","Khazna: first 200MW buildings complete, commissioning from 8 Dec 2026; not shown operating."),
 ("microsoft","Microsoft / Azure",1,"American lens · cloud","Microsoft took a $1.5bn minority equity stake in G42 in Apr 2024."),
 ("nvidia","NVIDIA",1,"American lens · chips","Supplies Grace Blackwell GB300 systems for Stargate UAE."),
 ("partners","OpenAI · Oracle · Cisco · SoftBank",1,"American lens · Stargate partners","OpenAI and Oracle operate; Cisco connectivity/security; SoftBank partner."),
 ("alibaba","Alibaba Cloud / Qwen",1,"Chinese lens · cloud","Dubai cloud-region presence, not AI-compute presence; Qwen reaches UAE indirectly as open-source base."),
 ("huawei","Huawei",1,"Chinese lens · application/ICT","UAE application/ICT presence (du MoU, AI Campus Alliance); G42 separation commitment, removal not independently verified."),
 ("cbuae","Central Bank of the UAE",2,"Regulator","Regulates banks, payments and onshore insurance."),
 ("banks","Banks",2,"Banking","Licensed banks under Central Bank supervision."),
 ("payments","Aani / Jaywan",2,"Payments","Instant payments and domestic card scheme."),
 ("freezones","DIFC / ADGM",2,"Free-zone finance","Financial free zones with their own regulators."),
 ("lines","Insurance lines",3,"Motor · property · life · health","Onshore insurance supervised by the Central Bank."),
 ("takaful","Takaful",3,"Islamic insurance","Sharia-compliant insurance operators."),
 ("re","Reinsurance / brokers",3,"Risk transfer","Reinsurers and brokers place and distribute risk."),
 ("tpa-gen","TPAs (general)",3,"Administration","Administrators run networks and claims; they do not carry risk."),
 ("reg","DHA · DoH · MOHAP",4,"Health regulators","Dubai, Abu Dhabi and federal health authorities."),
 ("rails","eClaimLink · Shafafiya · Riayati",4,"E-claims platforms","Mandatory e-claims and prior-request platforms by emirate."),
 ("hie","NABIDH · Malaffi",4,"Record exchange","Dubai and Abu Dhabi health record exchanges."),
 ("payers","Health insurers",4,"Payers","Insurers carry health risk; specific payer–TPA pairings are unknown without a plan source."),
 ("tpas","Health TPAs",4,"Claims administration","TPAs administer claims and provider networks."),
 ("providers","Providers",4,"Care delivery","Hospitals, clinics and pharmacies submit claims."),
 ("purehealth","PureHealth / Daman",4,"AI document processing","PureHealth launched AI document processing for Daman, Sep 2026; claims/prior authorisation named as future uses."),
 ("member","Policy holder",5,"The human","One person covered by a health policy, receiving care."),
 ("reviewer","Human reviewer",5,"Decision authority","The reviewer who can override the AI recommendation."),
]
S={
 "ms-g42":"https://blogs.microsoft.com/blog/2024/04/15/microsoft-and-g42-partner-to-accelerate-ai-innovation-in-uae-and-beyond/",
 "ms-uae":"https://blogs.microsoft.com/on-the-issues/2025/11/03/microsofts-15-2-billion-usd-investment-in-the-uae/",
 "stargate":"https://openai.com/index/introducing-stargate-uae/",
 "g42":"https://aiwiki.ai/wiki/g42",
 "alibaba":"https://hq-haiwhen.vercel.app/en/market-intel/AE-01",
 "cbuae":"https://www.kayrouzandassociates.com/insights/uae-health-insurance-employer-obligations-claims-disputes",
 "rails":"https://www.xamun.ai/blog/nabidh-malaffi-riayati-which-applies",
 "payers":"https://en.insurancear.org/health-insurance-companies-uae/",
 "dha":"https://gulfnews.com/uae/health/dubai-uses-ai-to-detect-unusual-health-insurance-claims-in-pilot-project-1.500777193",
 "reg":"https://theuaedaily.com/2026/12/04/who-regulates-ai-in-the-uae/",
 "stargate-live":"https://www.dcmarketinsights.com/news/khazna-finishes-buildings-for-first-200-mw-at-uae-us-ai-campus-moves-to-commissioning",
 "stargate-partners":"https://group.softbank/en/news/press/20250522",
 "alibaba-2019":"https://www.alibabacloud.com/en/press-room/tech-giant-alibaba-cloud-partners-with-uaes-group-42-to-host-first-mea-internet-summit?_p_lc=1",
 "k2":"https://indianexpress.com/article/technology/artificial-intelligence/uae-low-cost-model-deepseek-ai-sovereignty-10241782/lite/",
 "huawei-du":"https://www.du.ae/about/media-centre/newsdetail/du-and-huawei-partner-at-gitex-global-2026",
 "purehealth":"https://purehealth.ae/purehealth-launches-ai-powered-solution-to-enhance-access-to-healthcare-services-for-daman-members/",
}
# a,verb,b,date,status,confidence,evidence(documented/inferred/unknown),lens(us/cn/both),srckey,depth
R=[
 ("microsoft","invested $1.5bn for a minority equity stake in","g42","16 Apr 2024","contracted/operating","high","documented","us","ms-g42",1),
 ("g42","runs workloads on Azure from","microsoft","2024","operating","high","documented","us","ms-g42",1),
 ("microsoft","committed UAE investment across data centres including","khazna","3 Nov 2025","announced/contracted","high","documented","us","ms-uae",1),
 ("nvidia","supplies GB300 systems for","khazna","22 May 2025; 8 Dec 2026","built, commissioning; not shown operating","high","documented","us","stargate-live",1),
 ("partners","operate / connect / partner in Stargate UAE built by","khazna","22 May 2025","announced; first 200MW built, commissioning","high","documented","us","stargate-partners",1),
 ("g42","owns or controls","khazna","2026","operating","medium","documented","both","g42",1),
 ("alibaba","held a historical 2019 event partnership with","g42","26 Jun 2019","historical event; not current operational AI partnership","high","documented","cn","alibaba-2019",1),
 ("alibaba","open-source Qwen 2.5 base was used indirectly in MBZUAI/G42 K2 Think, not a partnership with","g42","9 Sep 2025","documented derivative use","high","documented","cn","k2",1),
 ("g42","committed to separation from","huawei","2024","commitment reported; complete equipment removal not independently verified","medium","documented","cn","ms-g42",1),
 ("huawei","has UAE application/ICT presence; no documented health-insurance link to","providers","Dec 2026","ICT/application layer; health link unknown","medium","unknown","cn","huawei-du",1),
 ("cbuae","regulates","banks","2026","operating","high","documented","both","cbuae",2),
 ("cbuae","oversees payment schemes","payments","2026","operating","medium","documented","both","cbuae",2),
 ("freezones","operate under separate regulators, distinct from","cbuae","2026","operating","medium","documented","both","reg",2),
 ("cbuae","regulates onshore insurers within","lines","16 Sep 2025","operating","medium","documented","both","cbuae",3),
 ("takaful","provides Sharia-compliant cover within","lines","2026","operating","medium","documented","both","payers",3),
 ("re","transfers risk for","lines","2026","operating","medium","documented","both","payers",3),
 ("tpa-gen","administers claims for","lines","2026","operating","medium","documented","both","payers",3),
 ("lines","includes health, detailed as","payers","2026","operating","medium","documented","both","payers",4),
 ("reg","mandates e-claims connection through","rails","2021–2026","operating","medium","documented","both","rails",4),
 ("rails","exchanges claims between providers and","payers","2026","operating","medium","documented","both","rails",4),
 ("hie","connects records for","providers","2026","operating","medium","documented","both","rails",4),
 ("payers","delegate claims administration to","tpas","2026","operating; specific pairings unknown","medium","documented","both","payers",4),
 ("tpas","administer claims submitted by","providers","2026","operating","medium","documented","both","payers",4),
 ("purehealth","launched AI document processing for Daman members, reaching","member","18 Sep 2026","launched; claims/prior authorisation future uses","high","documented","both","purehealth",4),
 ("payers","cover","member","1 Jan 2025 extension","operating","medium","documented","both","cbuae",5),
 ("reviewer","verifies AI-flagged claims before a decision affecting","member","9 Dec 2026","pilot reported; no published results","medium","documented","both","dha",5),
 ("g42","may supply AI capability used inside insurance operations, not proven for a named insurer, reaching","reviewer","24 Dec 2026","unknown","low","inferred","both","g42",5),
]
# depth transitions
T=[
 ("AI infrastructure → Financial institutions","inferred","A cloud provider serving the UAE does not prove a bank or insurer uses its AI."),
 ("Financial institutions → Insurance","documented","The Central Bank regulates onshore insurance."),
 ("Insurance → Health insurance","documented","Health is one insurance line, with its own regulators and e-claims platforms."),
 ("Health insurance → The human","documented","Mandatory cover reaches the policy holder; a human reviewer keeps decision authority in the DHA pilot."),
]
# Lens filtering: a foreign flag does NOT show that country alone. It shows
# the UAE viewed through that lens — the UAE nodes that have a documented
# link to/from a player of that country, and those connecting links.
# The UAE stage shows the UAE itself: UAE nodes and UAE-to-UAE links.
COUNTRY={"microsoft":"us","nvidia":"us","partners":"us","alibaba":"cn","huawei":"cn"}
nodes=[{"id":i,"n":n,"depth":d,"l":l,"d":s,"c":COUNTRY.get(i,"uae")} for i,n,d,l,s in N]
assert Counter(n["c"] for n in nodes)=={"uae":19,"us":3,"cn":2}
rels=[{"a":a,"v":v,"b":b,"date":dt,"st":st,"cf":cf,"ev":ev,"lens":lens,"src":S[k],"depth":dep} for a,v,b,dt,st,cf,ev,lens,k,dep in R]
_country={n["id"]:n["c"] for n in nodes}
def lens_view(country):
    # Links with exactly one UAE end and the other end in `country`.
    links=[r for r in rels if {_country[r["a"]],_country[r["b"]]}=={"uae",country}]
    uae_nodes={r["a"] if _country[r["a"]]=="uae" else r["b"] for r in links}
    return uae_nodes,links
US_NODES,US_LINKS=lens_view("us")
CN_NODES,CN_LINKS=lens_view("cn")
UAE_LINKS=[r for r in rels if _country[r["a"]]=="uae" and _country[r["b"]]=="uae"]
assert (len(US_NODES),len(US_LINKS))==(2,5),(US_NODES,US_LINKS)
assert (len(CN_NODES),len(CN_LINKS))==(2,4),(CN_NODES,CN_LINKS)
assert len(UAE_LINKS)==18
assert len(nodes)<=25
c=Counter(n["depth"] for n in nodes); assert max(c.values())<=7,c
ids={n["id"] for n in nodes}; assert all(r["a"] in ids and r["b"] in ids for r in rels)
html=r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>UAE AI Brain Map — Microscope</title>
<meta name="description" content="UAE AI Brain Map by Mohammed Abdallah: two lenses, China and America, one UAE stage, five depths to the human.">
<style>
:root{--bg:#08111d;--panel:#0e1c2e;--panel2:#12263d;--ink:#eef4fb;--muted:#a9bdd2;--gold:#d4af5a;--teal:#2fbf9b;--red:#e05252;--line:#24405f}
*{box-sizing:border-box}body{margin:0;background:var(--bg);transition:background .5s ease;color:var(--ink);font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;font-size:17px;line-height:1.55}
a{color:#8fd6c0}.wrap{max-width:980px;margin:0 auto;padding:20px 16px 70px}
.kicker{letter-spacing:.14em;text-transform:uppercase;color:var(--gold);font-size:13px;font-weight:700}
h1{font-size:clamp(32px,6vw,52px);line-height:1.1;margin:10px 0}.sub{color:var(--muted);font-size:18px;max-width:760px}
.stage{position:relative;border:2px solid var(--gold);border-radius:22px;padding:20px;background:var(--panel);margin-top:22px}
.close-x{position:absolute;top:12px;right:12px;width:48px;height:48px;border-radius:50%;border:2px solid var(--gold);background:var(--panel2);color:var(--ink);font-size:28px;line-height:1;font-weight:800;display:grid;place-items:center;z-index:2}
.close-x:hover{filter:brightness(1.2)}.close-x:focus-visible{outline:3px solid var(--teal);outline-offset:2px}
.stage h2,.stage .meta{padding-right:56px}
button{font:inherit;cursor:pointer}
.control-hint{color:var(--muted);margin:6px 0 0}.control-hint strong{color:var(--gold)}
.trail{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
.trail span{padding:8px 14px;border-radius:999px;border:1px solid var(--line);background:var(--panel2);color:var(--muted)}
.trail span[aria-current="true"]{color:var(--ink);border-color:var(--gold);font-weight:700}
h2{font-size:28px;margin:18px 0 4px}.hint{color:var(--muted);margin:0 0 16px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:10px}
.node{min-height:64px;padding:12px 14px;border-radius:14px;border:1.5px solid var(--line);background:var(--panel2);color:var(--ink);font-size:17px;font-weight:650;text-align:left}
.node small{display:block;font-weight:400;color:var(--muted);font-size:13.5px;margin-top:2px}
.node.selected{border-color:var(--gold);box-shadow:0 0 0 2px var(--gold) inset}
#panel{margin-top:18px;background:#0a1726;border:1.5px solid var(--gold);border-radius:18px;padding:18px;display:none}
#panel.open{display:block}#panel h3{margin:0 0 2px;font-size:24px}
.meta{color:var(--gold);font-weight:700;font-size:13px;letter-spacing:.06em;text-transform:uppercase}
.rel{border-top:1px solid var(--line);padding:11px 0}.verb{color:var(--teal);font-weight:700}
.facts{color:var(--muted);font-size:14.5px}.badge{display:inline-block;padding:1px 9px;border-radius:999px;border:1px solid var(--line);font-size:13px;margin-right:6px}
.badge.unknown{border-color:var(--red);color:#ff9a9a}.badge.inferred{border-color:var(--gold);color:var(--gold)}
.links{margin-top:18px}.links h3{margin:0 0 6px}
.doors{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px;margin-top:12px}
.door{border:1px dashed var(--line);border-radius:14px;padding:14px;color:var(--muted)}.door strong{color:var(--ink);display:block}
.method{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:18px;margin-top:30px}
footer{color:var(--muted);margin-top:22px;font-size:15px}
.scope{margin:22px auto 0;max-width:560px;background:var(--panel);border:1.5px solid var(--line);border-radius:22px;padding:14px 10px 6px}
.scope svg{width:100%;height:auto;display:block}
.scope .eye{transition:opacity .2s}.scope .eye.dim{opacity:.32}
.scope .ctl{cursor:pointer}.scope .ctl:focus{outline:none}.scope .ctl:focus-visible{filter:drop-shadow(0 0 6px var(--gold))}
.scope .ctl:hover{filter:brightness(1.18)}
.scope .layer rect.box{transition:stroke .2s}.scope .layer.active rect.box{stroke:var(--gold);stroke-width:3}
.scope .hit{fill:transparent}
.scope text{font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
#below[hidden]{display:none!important}
@media(max-width:640px){body{font-size:16.5px}.stage{padding:16px}}
body[data-theme="us"]{--bg:#101d3a;background:linear-gradient(160deg,#3c3b6e 0%,#101d3a 45%,#5a1622 100%)}
body[data-theme="cn"]{--bg:#3a0d0d;background:linear-gradient(160deg,#de2910 0%,#7a1208 55%,#3a0d0d 100%)}
body[data-theme="both"]{--bg:#1a1430;background:linear-gradient(90deg,#101d3a 0%,#1a1430 50%,#5a0f14 100%)}
body[data-theme="uae"]{--bg:#0d2018;background:linear-gradient(160deg,#00732f 0%,#0d2018 45%,#111 78%,#5a0f14 100%)}
</style></head><body><div class="wrap">
<figure class="scope" aria-label="Microscope diagram: American and Chinese eyepiece lenses, tube, UAE stage, infrastructure and industry depths beneath, light and the human at the base">
<svg viewBox="0 0 360 540" role="img" aria-labelledby="scope-title scope-desc">
<title id="scope-title">UAE AI Brain Map microscope</title>
<desc id="scope-desc">Two eyepiece lenses, American and Chinese, a tube above the UAE stage, five depths beneath the stage, and light with the human at the base.</desc>
<defs>
<clipPath id="clip-us"><circle cx="92" cy="52" r="38"/></clipPath>
<clipPath id="clip-cn"><circle cx="268" cy="52" r="38"/></clipPath>
<clipPath id="clip-stage"><rect x="132" y="312" width="96" height="18" rx="4"/></clipPath>
</defs>
<!-- eyepieces: flags instead of country names -->
<g id="eye-us" class="eye ctl" role="button" tabindex="0" aria-label="American eyepiece: view the UAE through the American lens">
 <g clip-path="url(#clip-us)"><rect x="50" y="10" width="84" height="84" fill="#fff"/>
 <path d="M50 16h84v7H50zM50 30h84v7H50zM50 44h84v7H50zM50 58h84v7H50zM50 72h84v7H50zM50 86h84v7H50z" fill="#b22234"/>
 <rect x="50" y="10" width="42" height="38" fill="#3c3b6e"/>
 <g fill="#fff"><circle cx="59" cy="19" r="2.4"/><circle cx="71" cy="19" r="2.4"/><circle cx="83" cy="19" r="2.4"/><circle cx="65" cy="29" r="2.4"/><circle cx="77" cy="29" r="2.4"/><circle cx="59" cy="39" r="2.4"/><circle cx="71" cy="39" r="2.4"/><circle cx="83" cy="39" r="2.4"/></g></g>
 <circle cx="92" cy="52" r="42" fill="none" stroke="#d4af5a" stroke-width="5"/>
 <text x="92" y="112" text-anchor="middle" fill="#eef4fb" font-size="13" font-weight="700">lens · tap</text>
</g>
<g id="eye-cn" class="eye dim ctl" role="button" tabindex="0" aria-label="Chinese eyepiece: view the UAE through the Chinese lens">
 <g clip-path="url(#clip-cn)"><rect x="226" y="10" width="84" height="84" fill="#de2910"/>
 <g fill="#ffde00"><path d="M252 24l3.2 9.8h10.3l-8.3 6 3.2 9.8-8.4-6.1-8.4 6.1 3.2-9.8-8.3-6h10.3z"/>
 <circle cx="278" cy="30" r="3.4"/><circle cx="284" cy="42" r="3.4"/><circle cx="284" cy="56" r="3.4"/><circle cx="278" cy="68" r="3.4"/></g></g>
 <circle cx="268" cy="52" r="42" fill="none" stroke="#d4af5a" stroke-width="5"/>
 <text x="268" y="112" text-anchor="middle" fill="#eef4fb" font-size="13" font-weight="700">lens · tap</text>
</g>
<g id="both-ctl" class="ctl" role="button" tabindex="0" aria-label="Both lenses: view the UAE through American and Chinese lenses together">
<circle cx="180" cy="52" r="30" class="hit"/><circle cx="180" cy="52" r="24" fill="#12263d" stroke="#d4af5a" stroke-width="3"/>
<path d="M180 28 a24 24 0 0 1 0 48 z" fill="#3c3b6e"/><path d="M180 28 a24 24 0 0 0 0 48 z" fill="#de2910"/>
<text x="180" y="57" text-anchor="middle" fill="#fff" font-size="11" font-weight="800">BOTH</text></g>
<!-- binocular tubes converging -->
<path d="M112 86 L158 150 M248 86 L202 150" stroke="#a9bdd2" stroke-width="18" stroke-linecap="round"/>
<path d="M112 86 L158 150 M248 86 L202 150" stroke="#24405f" stroke-width="8" stroke-linecap="round"/>
<!-- main tube: Look closer -->
<g id="tube-ctl" class="ctl" role="button" tabindex="0" aria-label="Tube: look closer, zoom one depth down">
<rect x="156" y="138" width="48" height="92" rx="10" fill="#12263d" stroke="#d4af5a" stroke-width="3"/>
<text x="180" y="184" text-anchor="middle" fill="#eef4fb" font-size="12.5" font-weight="800" transform="rotate(-90 180 184)">TUBE · LOOK CLOSER ↓</text></g>
<!-- focus knob: back up -->
<g id="focus-ctl" class="ctl" role="button" tabindex="0" aria-label="Focus knob: back up one depth">
<circle cx="46" cy="216" r="30" class="hit"/><circle cx="46" cy="216" r="23" fill="#12263d" stroke="#d4af5a" stroke-width="3"/>
<path d="M46 197 v38 M27 216 h38 M33 203 l26 26 M59 203 l-26 26" stroke="#a9bdd2" stroke-width="4" stroke-linecap="round"/>
<circle cx="46" cy="216" r="7" fill="#d4af5a"/>
<text x="46" y="260" text-anchor="middle" fill="#eef4fb" font-size="12.5" font-weight="800">Focus ↑</text>
<text x="46" y="276" text-anchor="middle" fill="#a9bdd2" font-size="11.5">back up</text></g>
<!-- arm -->
<path d="M292 150 C330 230 322 330 292 430" fill="none" stroke="#a9bdd2" stroke-width="16" stroke-linecap="round"/>
<path d="M292 150 C330 230 322 330 292 430" fill="none" stroke="#24405f" stroke-width="6" stroke-linecap="round"/>
<circle cx="292" cy="150" r="13" fill="#d4af5a"/>
<!-- objective: Look closer -->
<g id="objective-ctl" class="ctl" role="button" tabindex="0" aria-label="Objective lens: look closer, zoom one depth down">
<rect x="140" y="226" width="80" height="70" class="hit"/>
<path d="M158 230 L202 230 L190 268 L170 268 Z" fill="#d4af5a"/>
<path d="M170 268 L190 268 L180 292 Z" fill="#eef4fb" opacity=".85"/>
<text x="180" y="248" text-anchor="middle" fill="#08111d" font-size="11" font-weight="800">↓</text></g>
<!-- light cone to stage -->
<path d="M180 292 L118 326 L242 326 Z" fill="#d4af5a" opacity=".16"/>
<!-- stage: reset to top -->
<g id="stage-ctl" class="ctl" role="button" tabindex="0" aria-label="UAE stage: view the UAE itself">
<rect x="52" y="308" width="256" height="44" class="hit"/>
<rect x="62" y="326" width="236" height="20" rx="6" fill="#2a2110" stroke="#d4af5a" stroke-width="3"/>
<g clip-path="url(#clip-stage)"><rect x="132" y="312" width="96" height="6" fill="#00732f"/><rect x="132" y="318" width="96" height="6" fill="#fff"/><rect x="132" y="324" width="96" height="6" fill="#000"/><path d="M132 312h26l14 9-14 9h-26z" fill="#ff0000"/></g>
<rect x="132" y="312" width="96" height="18" rx="4" fill="none" stroke="#d4af5a" stroke-width="1.5"/>
<text x="180" y="343" text-anchor="middle" fill="#eef4fb" font-size="13" font-weight="800">STAGE · tap = UAE itself</text></g>
<!-- depths beneath stage -->
<g font-size="13.5" font-weight="650" fill="#eef4fb" text-anchor="middle">
 <g id="layer-1" class="layer ctl" role="button" tabindex="0" aria-label="Layer 1 · AI infrastructure: jump to depth 1"><rect x="76" y="354" width="208" height="28" class="hit"/><rect class="box" x="86" y="356" width="188" height="24" rx="7" fill="#12263d" stroke="#24405f"/><text x="180" y="373">1 · AI infrastructure</text></g>
 <g id="layer-2" class="layer ctl" role="button" tabindex="0" aria-label="Layer 2 · Financial institutions: jump to depth 2"><rect x="76" y="382" width="208" height="28" class="hit"/><rect class="box" x="86" y="384" width="188" height="24" rx="7" fill="#12263d" stroke="#24405f"/><text x="180" y="401">2 · Financial institutions</text></g>
 <g id="layer-3" class="layer ctl" role="button" tabindex="0" aria-label="Layer 3 · Insurance: jump to depth 3"><rect x="76" y="410" width="208" height="28" class="hit"/><rect class="box" x="86" y="412" width="188" height="24" rx="7" fill="#12263d" stroke="#24405f"/><text x="180" y="429">3 · Insurance</text></g>
 <g id="layer-4" class="layer ctl" role="button" tabindex="0" aria-label="Layer 4 · Health insurance: jump to depth 4"><rect x="76" y="438" width="208" height="28" class="hit"/><rect class="box" x="86" y="440" width="188" height="24" rx="7" fill="#12263d" stroke="#24405f"/><text x="180" y="457">4 · Health insurance</text></g>
</g>
<!-- base, light, human -->
<path d="M70 492 L290 492 L306 522 L54 522 Z" fill="#12263d" stroke="#d4af5a" stroke-width="3"/>
<circle cx="118" cy="507" r="11" fill="#d4af5a"/>
<text x="138" y="512" fill="#a9bdd2" font-size="13" font-weight="700">Light</text>
<g id="human-ctl" class="ctl" role="button" tabindex="0" aria-label="Base human: jump to human depth">
<rect x="196" y="486" width="104" height="38" class="hit"/>
<circle cx="226" cy="500" r="7" fill="#2fbf9b"/>
<path d="M226 508 v10 M214 514 h24" stroke="#2fbf9b" stroke-width="4" stroke-linecap="round"/>
<text x="242" y="512" fill="#eef4fb" font-size="13.5" font-weight="800">5 · Human</text></g>
</svg></figure>

<div id="below" hidden>
<section class="stage" id="stage-content" aria-live="polite">
<button class="close-x" id="close-x" type="button" aria-label="Hide this content" title="Hide">×</button>
<div class="meta" id="view-meta"></div>
<h2 id="view-title"></h2><p class="hint" id="view-hint"></p>
<div class="grid" id="grid"></div>
<div class="links" id="links-wrap"><h3 id="links-title"></h3><div id="links"></div></div>
</section>
</div><script>
const DEPTHS=__DEPTHS__,NODES=__NODES__,RELS=__RELS__,TRANS=__TRANS__;
const byId={};NODES.forEach(n=>byId[n.id]=n);
let lens='us',depth=1,current=null,view=null,country=null;
// country = active lens filter. 'us'/'cn' mean the UAE viewed through that
// lens (UAE nodes linked to that country's players + the connecting links),
// NOT that country alone. 'uae' means the UAE itself.
const CNAMES={us:'American',cn:'Chinese',uae:'UAE',both:'Both'};
const isCross=(r,c)=>(byId[r.a].c==='uae'&&byId[r.b].c===c)||(byId[r.b].c==='uae'&&byId[r.a].c===c);
const lensLinks=c=>c==='uae'
 ?RELS.filter(r=>byId[r.a].c==='uae'&&byId[r.b].c==='uae')
 :c==='both'?RELS.filter(r=>isCross(r,'us')||isCross(r,'cn'))
 :RELS.filter(r=>isCross(r,c));
const lensNodeIds=c=>c==='uae'
 ?new Set(NODES.filter(n=>n.c==='uae').map(n=>n.id))
 :new Set(lensLinks(c).map(r=>byId[r.a].c==='uae'?r.a:r.b));
const inFilter=n=>!country||lensNodeIds(country).has(n.id);
const relInFilter=r=>!country||lensLinks(country).includes(r);
const filterLabel=()=>country==='uae'?'UAE itself':country==='both'?'UAE through both lenses':'UAE through the '+CNAMES[country]+' lens';
const $=id=>document.getElementById(id);
function relHtml(r){const cls=r.ev==='unknown'?' unknown':r.ev==='inferred'?' inferred':'';
 return '<div class="rel">'+byId[r.a].n+' <span class="verb">'+r.v+'</span> '+byId[r.b].n+
 '<div class="facts"><span class="badge'+cls+'">'+r.ev+'</span><span class="badge">'+r.st+'</span>'+r.date+
 ' · confidence: '+r.cf+' · <a href="'+r.src+'" target="_blank" rel="noopener">source</a></div></div>';}
function litLinks(d){return RELS.filter(r=>r.depth===d&&relInFilter(r)&&(country||r.lens===lens||r.lens==='both'));}
function showLinks(title,rels){$('links-wrap').style.display='';$('links-title').textContent=title;
 $('links').innerHTML=rels.length?rels.map(relHtml).join(''):'<div class="rel">'+(country?'No documented links here for the '+filterLabel()+' in this dataset.':'No public evidence found here under this lens.')+'</div>';}
function nodeButtons(list,showDepth){$('grid').innerHTML='';
 if(!list.length){$('grid').innerHTML='<div class="rel">Nothing here under this filter.</div>';return;}
 list.forEach(n=>{const b=document.createElement('button');
  b.className='node';b.innerHTML=n.n+'<small>'+(showDepth?'Depth '+n.depth+' · ':'')+n.l+'</small>';
  b.onclick=()=>{current=n.id;view='node';render();scrollBelow();};$('grid').appendChild(b);});}
function render(){
 const eu=document.getElementById('eye-us'),ec=document.getElementById('eye-cn');
 if(eu)eu.classList.toggle('dim',lens!=='us'&&lens!=='both'); if(ec)ec.classList.toggle('dim',lens!=='cn'&&lens!=='both');
 for(let i=1;i<=4;i++){const el=document.getElementById('layer-'+i);if(el)el.classList.toggle('active',depth===i&&view!=='country');}
 if(!view)return;
 $('grid').innerHTML='';$('links-wrap').style.display='none';
 const lensName=lens==='us'?'American':'Chinese';
 if(view==='country'&&country){
  const name=CNAMES[country];
  if(country==='uae'){
   $('view-meta').textContent='UAE itself';
   $('view-title').textContent='UAE — Stage';
   $('view-hint').textContent='The UAE itself: UAE nodes, and only links between them.';
  }else if(country==='both'){
   $('view-meta').textContent='UAE through both lenses';
   $('view-title').textContent='UAE through both lenses';
   $('view-hint').textContent='UAE nodes connected to American or Chinese players, and the links connecting them. One view does not rule out the other.';
  }else{
   $('view-meta').textContent='UAE through the '+name+' lens';
   $('view-title').textContent='UAE through the '+name+' lens';
   $('view-hint').textContent='UAE nodes connected to '+name+' players, and the links connecting them. Not '+(country==='us'?'America':'China')+' alone.';
  }
  nodeButtons(NODES.filter(inFilter),true);
  showLinks('Links — '+filterLabel(),lensLinks(country));
 }else if(view==='node'&&current){
  const n=byId[current];
  $('view-meta').textContent='Depth '+n.depth+' · '+n.l;
  $('view-title').textContent=n.n;
  $('view-hint').textContent=n.d;
  showLinks(country?'Its links — '+filterLabel():'Its links — '+lensName+' lens',
   RELS.filter(r=>(r.a===current||r.b===current)&&relInFilter(r)&&(country||r.lens===lens||r.lens==='both')));
 }else{ // depth only, respecting any active lens filter
  $('view-meta').textContent='Depth '+depth+' only'+(country?' · '+filterLabel():' · '+lensName+' lens');
  $('view-title').textContent=depth+' · '+DEPTHS[depth-1][0];
  $('view-hint').textContent=country
   ?(country==='uae'?'UAE nodes at this depth, and only links between them.'
                    :country==='both'?'UAE nodes at this depth connected to American or Chinese players, and the links connecting them.':'UAE nodes at this depth connected to '+CNAMES[country]+' players, and the links connecting them.')
   :DEPTHS[depth-1][1];
  nodeButtons(NODES.filter(n=>n.depth===depth&&inFilter(n)),false);
  showLinks(country?'Links — '+filterLabel():'Lit links — '+lensName+' lens',litLinks(depth));
 }
}
let revealed=false;
function scrollBelow(){requestAnimationFrame(()=>$('stage-content').scrollIntoView({behavior:'smooth',block:'start'}));}
function reveal(){const below=$('below');below.hidden=false;
 document.querySelectorAll('.scope .ctl').forEach(el=>el.setAttribute('aria-expanded','true'));
 revealed=true;scrollBelow();}
function hideBelow(){delete document.body.dataset.theme;$('below').hidden=true;view=null;current=null;country=null;revealed=false;
 document.querySelectorAll('.scope .ctl').forEach(el=>el.setAttribute('aria-expanded','false'));
 render();document.querySelector('.scope').scrollIntoView({behavior:'smooth',block:'start'});}
$('close-x').addEventListener('click',hideBelow);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&revealed)hideBelow();});
function bind(id,fn){const el=document.getElementById(id);if(!el)return;
 el.setAttribute('aria-controls','below');el.setAttribute('aria-expanded','false');
 const go=()=>{fn();render();reveal();};
 el.addEventListener('click',go);
 el.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go();}});}
function setTheme(t){document.body.dataset.theme=t;}
bind('eye-us',()=>{lens='us';country='us';depth=1;current=null;view='country';setTheme('us');});
bind('eye-cn',()=>{lens='cn';country='cn';depth=1;current=null;view='country';setTheme('cn');});
bind('both-ctl',()=>{lens='both';country='both';depth=1;current=null;view='country';setTheme('both');});
const closer=()=>{if(depth<5)depth++;current=null;view='depth';};
bind('tube-ctl',closer);bind('objective-ctl',closer);
bind('focus-ctl',()=>{if(depth>1)depth--;current=null;view='depth';});
bind('stage-ctl',()=>{depth=1;country='uae';current=null;view='country';setTheme('uae');});
for(let i=1;i<=4;i++)bind('layer-'+i,()=>{depth=i;current=null;view='depth';});
bind('human-ctl',()=>{depth=5;current=null;view='depth';});
render();
</script></body></html>
"""
html=(html.replace("__DEPTHS__",json.dumps(DEPTHS)).replace("__NODES__",json.dumps(nodes))
 .replace("__RELS__",json.dumps(rels)).replace("__TRANS__",json.dumps(T)).replace("__COUNT__",str(len(nodes))))
out=pathlib.Path(__file__).parent
(out/"index.html").write_text(html)
table=["# Microscope v1 — nodes and links table","","Written before the screen, per Claude's advice.","","## Nodes","",
 "| Depth | Node | Layer | One sentence |","|---|---|---|---|"]
for n in nodes: table.append(f"| {n['depth']} {DEPTHS[n['depth']-1][0]} | {n['n']} | {n['l']} | {n['d']} |")
table+=["","## Links","","| Depth | Link | Date | Status | Confidence | Evidence | Lens | Source |","|---|---|---|---|---|---|---|---|"]
for r in rels: table.append(f"| {r['depth']} | {byId if False else ''}{[n['n'] for n in nodes if n['id']==r['a']][0]} {r['v']} {[n['n'] for n in nodes if n['id']==r['b']][0]} | {r['date']} | {r['st']} | {r['cf']} | {r['ev']} | {r['lens']} | {r['src']} |")
table+=["","## Steps down",""]+[f"- {a}: **{b}** — {c}" for a,b,c in T]
(out/"Nodes_Links_Table.md").write_text("\n".join(table)+"\n")
(out/"README.md").write_text(f"""# UAE AI Brain Map — microscope v1 (local preview)

Built 26 December 2026 for Mohammed Abdallah; four-AI corrections applied and published to GitHub/Vercel 26 December 2026. Nothing posted to LinkedIn.

Mohammed's concept, Claude's structure: two lenses (China, America), one UAE stage,
five depths one at a time — AI infrastructure → financial institutions → insurance →
health insurance → the human. Lens switch changes lit links only; layout stays still.
The drawn microscope is the sole control centre: eyepieces view the UAE through that lens, tube/objective look closer, focus knob backs up, UAE stage shows the UAE itself, layers/human jump to depth. Trail is display only. Other industries are closed doors marked later.
Initially only the microscope is visible. Clicking a microscope part reveals only that part's content below — lens, stage, depth, or a single node — and nothing else. Country flags replace country names on the lenses and stage (accessible labels keep the names); clicking a lens/stage recolours the background in its flag colours (US red/white/blue, China red/gold, UAE red/green/white/black), and × restores the default background. Lens filtering: American flag = UAE through American lens; Chinese flag = UAE through Chinese lens; BOTH prism = UAE through both lenses; UAE stage = UAE itself. Filter holds until × clears it. Corrections: Microsoft $1.5bn minority equity in G42; Alibaba-G42 historical 2019 event, Qwen indirect open-source derivative use; Huawei separation commitment not verified removal, UAE application/ICT presence; Stargate first 200MW built and commissioning 8 Dec 2026, not shown operating, partners OpenAI/Oracle/Cisco/SoftBank; PureHealth/Daman AI document processing Sep 2026; unverified China-UAE partnership figure deleted; specific payer-TPA pairings remain unknown. A clear × button on the shown content hides it again, returning to microscope only (Escape also hides).

- Nodes: {len(nodes)} total , per depth {dict(sorted(c.items()))} 
- Links: {len(rels)}, each one verb, date, status, confidence, evidence type, lens, source
- Steps down marked documented / inferred / unknown; no public source is not drawn as fact
- Human end: policy holder + human reviewer who can override the AI
- Table first: Nodes_Links_Table.md · Data: America_Data_2026-12-24.md, China_UAE_Data_2026-12-24.md
- Rebuild: python3 build.py · Preview: open index.html locally · Publish only on Mohammed's word
""")
print(len(nodes),"nodes",dict(sorted(c.items())),len(rels),"links")
