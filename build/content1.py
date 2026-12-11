"""Costa Rica Expat Life: Start here (7) and Residency (9)."""
from helpers import *  # noqa: F401,F403

T = " | Costa Rica Expat Life"


def pg(path, kicker, title, h1, desc, lead, facts, body, sources, related, faq):
    return {"path": path, "title": title + T, "h1": h1, "kicker": kicker, "description": desc, "lead": lead,
            "checked": CHECKED, "facts": facts, "body": body, "sources": sources, "related": related, "faq": faq}


GS = "Start here"
RS = "Residency"

PAGES1 = [
pg("/getting-started/start-here/", GS, "Moving to Costa Rica: A Step-by-Step Roadmap (2026)",
"Moving to Costa Rica: the roadmap", "A step-by-step roadmap for moving to Costa Rica in 2026: deciding, scouting, choosing a residency route, documents, healthcare, money, shipping and your first months.",
"Moving to Costa Rica follows a fairly predictable path: decide if it really suits you, scout the regions, choose a residency route you qualify for, gather and apostille your documents, arrange health cover and banking, then ship or sell your belongings and settle in. Most people take six to twelve months from deciding to landing. This page is the map; each step links to a detailed guide.",
[("Typical planning time", "6–12 months"), ("Main residency routes", "Pensionado, rentista, inversionista"), ("Healthcare", "Caja membership required for residents"), ("Tax system", "Territorial")],
"""
<h2 id="decide">1. Decide whether Costa Rica suits you</h2>
<p>Costa Rica offers nature, stability and a large expat community, but it's no longer cheap: the colón strengthened by about 11% against the US dollar in 2026, and many visitors are surprised by grocery, car and electricity prices. Read <a href="/getting-started/pros-and-cons/">the honest pros and cons</a> and compare it with <a href="/getting-started/costa-rica-vs-panama/">Panama</a> and <a href="/getting-started/costa-rica-vs-mexico/">Mexico</a>.</p>

<h2 id="scout">2. Scout before you commit</h2>
<p>Spend two to three weeks visiting the regions on your shortlist, ideally including some of the rainy season. Stay one to three weeks in each area that interests you rather than rushing through. See <a href="/getting-started/scouting-trip/">planning a scouting trip</a> and <a href="/where-to-live/compared/">where to live</a>.</p>

<h2 id="residency">3. Choose a residency route</h2>
<p>Most retirees use <strong>pensionado</strong> (a lifetime pension of at least US$1,000 a month). People with investment income or savings use <strong>rentista</strong> (US$2,500 a month for two years, or a US$60,000 deposit). Investors use <strong>inversionista</strong> (at least US$150,000). Remote workers often start with the <strong>digital nomad</strong> stay, which isn't residency. See <a href="/residency/residency-options/">residency options</a>.</p>

<h2 id="documents">4. Gather documents</h2>
<p>Birth and marriage certificates and a police record check, apostilled at home and translated in Costa Rica, plus proof of income or investment. This is the slowest part; start early. See <a href="/residency/residency-documents/">residency documents</a>.</p>

<h2 id="health-money">5. Arrange health cover and money</h2>
<p>All residents must join the Caja, the public health system, and most expats add private insurance. Plan how you'll bank and move money; opening a Costa Rican account can take time. See <a href="/healthcare/the-caja/">the Caja</a> and <a href="/money/banking/">banking</a>.</p>

<h2 id="move">6. Move your life</h2>
<p>Decide what to ship, store or sell, plan for pets, and think twice before importing a car. Rent first in the area you've chosen while you get to know it. See <a href="/moving/shipping-belongings/">shipping</a> and <a href="/moving/renting-long-term/">renting</a>.</p>

<h2 id="arrive">7. Your first months</h2>
<p>Open accounts, register with the Caja, set up phone and internet, and start Spanish if you haven't. See <a href="/getting-started/first-30-days/">your first 30 days</a>.</p>
""" + spanish_box(),
[SRC_RT_RES, SRC_DGME, SRC_CCSS, SRC_FX],
["/residency/residency-options/", "/money/cost-of-living/", "/where-to-live/compared/"],
[("How long does it take to move to Costa Rica?", "Most people take six to twelve months from deciding to moving, mainly because gathering, apostilling and translating documents for residency takes time."),
 ("Can I move to Costa Rica without residency?", "You can stay as a tourist for up to the number of days stamped on entry, up to 180 days, but living there long term needs a residency category. Repeated border runs are risky and can lead to refused entry.")]),

pg("/getting-started/pros-and-cons/", GS, "Pros and Cons of Living in Costa Rica: An Honest Look",
"The pros and cons of living in Costa Rica", "The honest pros and cons of living in Costa Rica in 2026: nature, stability and community against high costs, the strong colón, bureaucracy, roads and crime.",
"Costa Rica draws expats for good reasons: stable democracy, no army since 1948, outstanding nature, a mild climate in the Central Valley, a universal public health system and a large English-speaking community. The downsides are real too: it's now one of Latin America's most expensive places to live in dollar terms, bureaucracy is slow, roads are poor in places, and property crime has risen.",
[("Political stability", "Long-standing democracy"), ("Cost in US$ terms", "High for the region"), ("Bureaucracy", "Slow, paper-heavy"), ("Healthcare", "Universal Caja + private")],
"""
<h2 id="pros">The pros</h2>
<ul>
<li><strong>Stability:</strong> a long democratic tradition and no army since 1948.</li>
<li><strong>Nature:</strong> about a quarter of the land is protected, and wildlife is part of daily life.</li>
<li><strong>Climate choice:</strong> spring-like weather in the Central Valley, hot beaches a few hours away.</li>
<li><strong>Healthcare:</strong> residents join the Caja, and good private hospitals are close to the main expat areas.</li>
<li><strong>Community:</strong> established expat communities in many regions, with English widely spoken in tourist areas.</li>
<li><strong>Territorial tax:</strong> foreign-source income generally isn't taxed in Costa Rica.</li>
</ul>

<h2 id="cons">The cons</h2>
<ul>
<li><strong>Cost:</strong> the dollar fell to about ₡440–450 in late 2026, a 20-year low, raising costs for anyone living on dollars. Cars and imported goods are expensive. See <a href="/money/cost-of-living/">cost of living</a>.</li>
<li><strong>Bureaucracy:</strong> residency, banking and car paperwork take patience and often a lawyer.</li>
<li><strong>Roads and traffic:</strong> Central Valley traffic is heavy and many rural roads are gravel.</li>
<li><strong>Crime:</strong> burglary and theft are common concerns; security is part of choosing a home. See <a href="/getting-started/is-costa-rica-safe/">safety</a>.</li>
<li><strong>Rain:</strong> the wet season can be long and heavy in many regions.</li>
</ul>

<h2 id="who">Who tends to thrive</h2>
<p>People who learn some Spanish, budget generously, accept slower processes and choose their region carefully after a proper scouting visit.</p>
""",
[SRC_RT_LATAM, SRC_FX, SRC_US, wiki("Costa_Rica", "Wikipedia: Costa Rica")],
["/getting-started/costa-rica-vs-panama/", "/money/cost-of-living/", "/getting-started/is-costa-rica-safe/"],
[("Is Costa Rica a good place to retire?", "For many people, yes: stability, nature, healthcare and a big expat community. But it's expensive for the region, so budget carefully and visit first."),
 ("What do expats dislike about Costa Rica?", "The most common complaints are high prices, slow bureaucracy, traffic and road conditions, and property crime.")]),

pg("/getting-started/is-costa-rica-safe/", GS, "Is Costa Rica Safe to Live In? Crime, Security and Natural Hazards",
"Is Costa Rica safe to live in?", "Safety in Costa Rica for expats: crime trends, burglary and theft, choosing a secure home, road safety, earthquakes, volcanoes and how to stay safe.",
"Costa Rica remains safer than most of Central America, and most expats live there without serious incidents. But crime has risen in recent years, mostly linked to the drug trade, and the US State Department has rated Costa Rica Level 2, \"exercise increased caution\", since April 2026. For residents, the everyday concerns are burglary, theft from cars and homes, and road safety.",
[("US advisory", "Level 2, exercise increased caution"), ("Emergency number", "911"), ("Common concern", "Burglary and theft"), ("Natural hazards", "Earthquakes, volcanoes, floods")],
"""
<h2 id="crime">Crime</h2>
<p>Violent crime is concentrated in certain urban areas and linked to drug trafficking. Expats are more likely to face burglary, theft from cars, and occasional scams. Rural homes left empty for long periods are more vulnerable.</p>

<h2 id="home">Choosing a secure home</h2>
<ul>
<li>Gated communities or condos with guards are popular, especially in the Central Valley and Guanacaste.</li>
<li>Bars on windows, an alarm with monitoring, and good lighting are normal.</li>
<li>Get to know neighbours; many communities have WhatsApp security groups.</li>
<li>Arrange a house-sitter or property manager if you'll be away for months.</li>
</ul>

<h2 id="roads">Road safety</h2>
<p>Traffic accidents are a bigger risk than crime for many residents. Avoid driving at night on rural roads, watch for motorcycles and pedestrians, and never drive through flooded rivers.</p>

<h2 id="nature">Natural hazards</h2>
<p>Costa Rica has frequent earthquakes and several active volcanoes, and heavy rain causes floods and landslides. Ask about a property's flood and landslide history and buildings' construction standards.</p>
""",
[SRC_US, SRC_GC, wiki("Crime_in_Costa_Rica", "Wikipedia: Crime in Costa Rica")],
["/getting-started/pros-and-cons/", "/moving/renting-long-term/", "/where-to-live/compared/"],
[("Is Costa Rica safe for retirees?", "Most retirees live there without serious problems. Choose a secure home, use common sense with valuables and cars, and avoid night driving."),
 ("Which areas of Costa Rica are safest?", "Safety varies by neighbourhood more than by region. Talk to residents and local police, and visit at different times of day before choosing.")]),

pg("/getting-started/scouting-trip/", GS, "Planning a Scouting Trip to Costa Rica Before You Move",
"Planning a scouting trip to Costa Rica", "How to plan a scouting trip before moving to Costa Rica: how long to go, which season, regions to compare, questions to ask and what to check in each town.",
"A scouting trip is the most valuable thing you can do before moving. Plan two to three weeks, visit no more than three or four areas, and spend real time in each: shop at the supermarket, drive the roads at rush hour, visit the nearest hospital, and talk to people who've lived there for years. If you can, go in the rainy season, when you'll see each place at its least flattering.",
[("Length", "2–3 weeks"), ("Best season to scout", "Rainy season, about May–Nov"), ("Areas to compare", "3–4 at most"), ("Book", "Furnished stays, not hotels, if possible")],
"""
<h2 id="plan">Plan the route</h2>
<p>Pick areas with different characters: for example, a Central Valley town such as Atenas or Grecia, a beach area in Guanacaste, and the Costa Ballena. See <a href="/where-to-live/compared/">where to live</a>. Stay at least a few nights in each, ideally one to three weeks if you have the time, in an apartment or house rather than a resort.</p>

<h2 id="checklist">What to check in each place</h2>
<ul>
<li>Distance to the nearest hospital and private clinic.</li>
<li>Supermarket prices and what's available.</li>
<li>Internet speed and mobile coverage at the actual address.</li>
<li>Road conditions in the rain, and traffic at commuter times.</li>
<li>Noise: dogs, roosters, bars, construction.</li>
<li>The expat and local community: try a meet-up or market day.</li>
</ul>

<h2 id="people">Who to talk to</h2>
<p>Long-term residents, a local lawyer, a property manager and, if you're thinking of buying, a reputable agent. Ask what surprised them and what they'd do differently.</p>
""",
[SRC_ICT, SRC_GC],
["/where-to-live/compared/", "/getting-started/start-here/", "/moving/renting-long-term/"],
[("How long should a scouting trip to Costa Rica be?", "Two to three weeks lets you see three or four areas properly. More time in fewer places beats a rushed tour."),
 ("When is the best time for a scouting trip?", "The rainy season, roughly May to November, shows you each area at its most challenging, which is what you want to know before moving.")]),

pg("/getting-started/first-30-days/", GS, "Your First 30 Days in Costa Rica: A Settling-In Checklist",
"Your first 30 days in Costa Rica", "What to do in your first month after moving to Costa Rica: phone, banking, Caja, residency follow-up, driving, internet, security and community.",
"Your first month in Costa Rica is about getting the basics working: a local phone number, banking, internet, transport and a sense of the neighbourhood. If your residency is still in process, keep your lawyer's paperwork with you and stay on top of entry stamps and deadlines.",
[("First errand", "Local SIM and number"), ("Payments", "SINPE Móvil needs a local account"), ("If residency is pending", "Keep the comprobante with you"), ("Driving", "Foreign licence rules apply")],
"""
<h2 id="week-1">Week 1</h2>
<ul>
<li>Get a local SIM (Kölbi, Claro or Liberty) so you can use WhatsApp with a Costa Rican number. See <a href="/moving/phones-and-internet/">phones and internet</a>.</li>
<li>Locate your nearest EBAIS (public clinic), private clinic and pharmacy.</li>
<li>Check the home's security, gas supply and water tank.</li>
</ul>

<h2 id="weeks-2-4">Weeks 2–4</h2>
<ul>
<li>Start opening a bank account; it may take several visits. Local accounts unlock SINPE Móvil, the instant payment app most Costa Ricans use. See <a href="/money/banking/">banking</a>.</li>
<li>Arrange internet installation at home; fibre is widely available in towns.</li>
<li>Follow up with your lawyer on residency and, once you're a resident, register with the Caja.</li>
<li>Join local community groups and find a Spanish class.</li>
</ul>
""" + spanish_box() + mail_box(),
[SRC_CCSS, SRC_DGME, SRC_TT_DRIVE],
["/getting-started/start-here/", "/money/banking/", "/moving/phones-and-internet/"],
[("What is SINPE Móvil?", "Costa Rica's instant payment system, used to pay people and businesses by phone number. You need a Costa Rican bank account to use it."),
 ("What should I do first after moving to Costa Rica?", "Get a local phone number, find your nearest clinic, and start the bank account and internet set-up, which can take time.")]),

pg("/getting-started/costa-rica-vs-panama/", GS, "Costa Rica vs Panama for Expats: Residency, Costs and Lifestyle Compared",
"Costa Rica vs Panama for expats", "Costa Rica or Panama for retirement or relocation? Residency routes, permanent residency timelines, costs, healthcare, taxes and lifestyle compared for 2026.",
"Costa Rica and Panama are the two most popular Central American countries for North American expats, and they're close in many ways: territorial tax systems, good private healthcare and established expat communities. The big differences are residency (Panama's routes can lead to permanent residency much faster), cost (Panama is usually cheaper and uses the US dollar), and lifestyle (Costa Rica's eco-culture versus Panama's big modern capital).",
[("Permanent residency", "CR: after 3 years; Panama: often granted directly"), ("Currency", "Colón vs US dollar"), ("Cost of living", "Panama usually lower"), ("Tax", "Both territorial")],
"""
<h2 id="residency">Residency</h2>
<p>In Costa Rica, pensionado, rentista and inversionista are temporary residencies, renewed every two years until you can apply for permanent residency after three years. Panama's Pensionado visa and some investor routes lead to permanent residency much sooner. See <a href="/residency/residency-options/">Costa Rica's routes</a> and, for Panama, <a href="https://panamaexpatlife.com/residency/">Panama Expat Life's residency guide</a>.</p>

<h2 id="costs">Costs</h2>
<p>Panama is generally cheaper for housing, cars and dining, and its use of the US dollar removes currency risk for dollar earners. Costa Rica became noticeably more expensive in 2026 as the colón strengthened. See <a href="/money/cost-of-living/">cost of living in Costa Rica</a>.</p>

<h2 id="health">Healthcare</h2>
<p>Costa Rica requires all residents to join the Caja, which gives access to the public system for a monthly contribution. Panama relies more on private insurance. Both have good private hospitals in their capitals.</p>

<h2 id="lifestyle">Lifestyle</h2>
<p>Costa Rica is greener and more eco-focused, with expat communities spread through the Central Valley and along both coasts. Panama offers a cosmopolitan capital, the Canal economy, and strong communities in Boquete, Coronado and Pedasí.</p>

<h2 id="decide">How to decide</h2>
<p>Visit both. If Panama comes out ahead, our sister site <a href="https://panamaexpatlife.com/">Panama Expat Life</a> covers the move in detail, and <a href="https://www.panama-properties.com">Panama Properties</a>, a licensed brokerage that works with our team, represents buyers across Panama at no fee to the buyer.</p>
""",
[SRC_RT_LATAM, ("Tico Times: Is Panama the new Costa Rica? (Aug 2026)", "https://ticotimes.net/2026/08/12/is-panama-the-new-costa-rica-a-2026-expat-real-estate-investor-comparison"), SRC_RT_RES, ("Panama Expat Life", "https://panamaexpatlife.com/")],
["/residency/residency-options/", "/money/cost-of-living/", "/getting-started/costa-rica-vs-mexico/"],
[("Is Panama cheaper than Costa Rica?", "Generally yes, especially for housing, cars and dining out, and Panama uses the US dollar."),
 ("Is it easier to get residency in Panama or Costa Rica?", "Panama's main routes can lead to permanent residency much faster. In Costa Rica you hold temporary residency for three years before applying for permanent.")]),

pg("/getting-started/costa-rica-vs-mexico/", GS, "Costa Rica vs Mexico for Expats: Which Is Better in 2026?",
"Costa Rica vs Mexico for expats", "Costa Rica or Mexico for expats and retirees in 2026: residency, cost of living, healthcare, taxes, safety and lifestyle compared.",
"Mexico is bigger, cheaper and closer to home for most North Americans, with a huge range of cities and a large expat population. Costa Rica is smaller, greener and more expensive, but many people find it calmer and easier to navigate. Tax is a key difference: Costa Rica taxes only Costa Rican-source income, while Mexico taxes residents on worldwide income once tax-residency conditions are met.",
[("Cost of living", "Mexico usually lower"), ("Tax", "CR territorial; Mexico worldwide for tax residents"), ("Distance from US/Canada", "Mexico closer"), ("Variety", "Mexico far larger")],
"""
<h2 id="cost">Cost</h2>
<p>Mexico is usually cheaper, especially outside the most popular expat towns. Costa Rica's prices rose in dollar terms during 2026. See <a href="/money/cost-of-living/">cost of living in Costa Rica</a>.</p>

<h2 id="tax">Tax</h2>
<p>Costa Rica's territorial system means pensions and investment income from abroad are generally not taxed locally. Mexico taxes its tax residents on worldwide income, though treaties help avoid double tax. Get advice for your situation. See <a href="/money/taxes-in-costa-rica/">taxes in Costa Rica</a>.</p>

<h2 id="residency">Residency</h2>
<p>Mexico's temporary and permanent residency are based on income or savings and are applied for at a Mexican consulate first. Costa Rica's routes are explained in <a href="/residency/residency-options/">residency options</a>.</p>

<h2 id="lifestyle">Lifestyle</h2>
<p>Mexico offers big colonial cities, beaches and mountain towns, with deep culture and food. Costa Rica's appeal is nature, a slower pace and a strong eco-culture.</p>
""",
[SRC_RT_LATAM, SRC_RT_TAX, SRC_RT_RES],
["/getting-started/costa-rica-vs-panama/", "/money/taxes-in-costa-rica/", "/getting-started/pros-and-cons/"],
[("Is Costa Rica more expensive than Mexico?", "Usually yes, especially for housing, cars and imported goods."),
 ("Does Costa Rica tax foreign income?", "Generally no. Costa Rica's territorial system taxes Costa Rican-source income. Get personal advice, especially if you'll earn locally.")]),

# ---------------------------------------------------------------- RESIDENCY
pg("/residency/residency-options/", RS, "Costa Rica Residency Options in 2026: Pensionado, Rentista, Investor and Digital Nomad",
"Costa Rica residency options compared", "Costa Rica's residency routes in 2026 compared: pensionado (US$1,000/month), rentista (US$2,500/month or US$60,000 deposit), inversionista (US$150,000) and the digital nomad stay.",
"Most North Americans and Europeans who move to Costa Rica use one of three temporary residency categories: pensionado for people with a lifetime pension, rentista for people with stable passive income or savings, and inversionista for investors. Each is granted for up to two years at a time and renewed; after three years you can apply for permanent residency. Remote workers often use the separate digital nomad stay, which is not residency and doesn't count towards permanent status.",
[("Pensionado", "Lifetime pension of US$1,000+/month"), ("Rentista", "US$2,500/month for 2 years, or US$60,000 deposit"), ("Inversionista", "Investment of US$150,000+"), ("Permanent residency", "After 3 years of temporary")],
"""
<h2 id="compare">The routes at a glance</h2>
<ul>
<li><strong><a href="/residency/pensionado/">Pensionado</a>:</strong> a guaranteed lifetime pension of at least US$1,000 a month, such as Social Security, CPP/OAS or a company pension.</li>
<li><strong><a href="/residency/rentista/">Rentista</a>:</strong> stable income of at least US$2,500 a month guaranteed for at least two years, or a US$60,000 deposit in a Costa Rican bank.</li>
<li><strong><a href="/residency/inversionista/">Inversionista</a>:</strong> an investment of at least US$150,000 in property, shares, or a productive project.</li>
<li><strong><a href="/residency/digital-nomad-visa/">Digital nomad stay</a>:</strong> US$3,000 a month (US$4,000 with family) from foreign sources; one year, renewable once.</li>
</ul>
<p>Family routes also exist: spouses, parents and children of Costa Rican citizens can apply directly for permanent residency.</p>

<h2 id="rules">Rules that apply to all three</h2>
<ul>
<li><strong>No local employment:</strong> temporary residents in these categories can't take a salaried job in Costa Rica, though foreign income is fine and owning a business is often possible.</li>
<li><strong>The Caja:</strong> every resident must join the public health system and keep contributions up to date; renewals check this. See <a href="/healthcare/the-caja/">the Caja</a>.</li>
<li><strong>Time in the country:</strong> temporary residents are expected to spend part of each year in Costa Rica; many lawyers cite at least four months a year. Confirm the current rule for your category with your lawyer.</li>
<li><strong>Renewal:</strong> temporary residency runs for up to two years and must be renewed, with proof you still qualify.</li>
</ul>

<h2 id="fees">Government fees</h2>
<p>Expect a US$50 application fee (plus US$200 more for investor files), document fees, a US$25 migration social fund charge at grant and each renewal, and about US$128 plus commission for the DIMEX card. Lawyers' fees are separate. See <a href="/residency/dimex-card-and-renewals/">DIMEX and renewals</a>.</p>

<h2 id="incentives">The end of Law 9996 incentives</h2>
<p>Law 9996 gave new residents tax breaks such as a duty-free shipment of household goods, up to two vehicles free of import tax and a cut in property transfer tax. These closed to new applicants on 14 July 2026. The residency thresholds themselves didn't change.</p>
""",
[SRC_RT_RES, SRC_RT_RES2, SRC_DGME, ("Golden Harbors: Investor vs Rentista vs Pensionado (Aug 2026)", "https://goldenharbors.com/articles/costa-rica-residency-comparison")],
["/residency/pensionado/", "/residency/rentista/", "/residency/residency-documents/"],
[("What is the easiest residency in Costa Rica?", "For retirees with a pension of US$1,000 a month or more, pensionado is usually the simplest. Others with savings often use rentista's US$60,000 deposit option."),
 ("Can I work in Costa Rica with pensionado or rentista residency?", "Not as an employee of a Costa Rican company. Foreign income is fine. Permanent residents can work freely.")]),

pg("/residency/pensionado/", RS, "Costa Rica Pensionado Residency: Requirements and Process (2026)",
"Pensionado residency in Costa Rica", "Costa Rica's pensionado (retiree) residency in 2026: the US$1,000 lifetime pension rule, which pensions qualify, dependants, documents, Caja, renewals and the path to permanent residency.",
"Pensionado is Costa Rica's retiree residency. You qualify with a guaranteed lifetime pension of at least US$1,000 a month, such as US Social Security, Canada's CPP and OAS, a government pension or a private pension. One pension can cover a spouse and dependent children. You hold temporary residency for three years, renewing it, and can then apply for permanent residency.",
[("Income", "Lifetime pension, US$1,000+/month"), ("Covers", "Spouse and dependants on one pension"), ("Work", "No local employment"), ("Permanent residency", "Apply after 3 years")],
"""
<h2 id="qualify">Which pensions qualify</h2>
<p>The pension must be permanent and paid for life. Government pensions, Social Security, CPP/OAS, company pensions and some annuities can qualify; you'll need an official letter from the payer, apostilled. A savings balance or a fixed-term payout doesn't count, but may qualify for <a href="/residency/rentista/">rentista</a>.</p>

<h2 id="process">The process</h2>
<ol>
<li>Gather documents: pension letter, birth and marriage certificates and police check, apostilled. See <a href="/residency/residency-documents/">documents</a>.</li>
<li>Have them officially translated into Spanish in Costa Rica.</li>
<li>File with the immigration authority (DGME), usually through a lawyer, and register fingerprints.</li>
<li>Once approved, join the Caja and get your <a href="/residency/dimex-card-and-renewals/">DIMEX card</a>.</li>
</ol>

<h2 id="obligations">Ongoing obligations</h2>
<ul>
<li>Show at renewal that the pension continues; many lawyers advise converting at least the qualifying amount into colones in Costa Rica each year, so keep records.</li>
<li>Keep Caja contributions up to date.</li>
<li>Spend the required time in Costa Rica each year; ask your lawyer for the current rule.</li>
</ul>
""",
[SRC_RT_RES, SRC_RT_RES2, SRC_DGME],
["/residency/residency-options/", "/healthcare/the-caja/", "/residency/permanent-residency-and-citizenship/"],
[("Does Social Security qualify for Costa Rica pensionado?", "Yes, if it's at least US$1,000 a month. You'll need an official, apostilled benefit letter."),
 ("Can my spouse be included in pensionado residency?", "Yes. A spouse and dependent children can be included as dependants on one qualifying pension.")]),

pg("/residency/rentista/", RS, "Costa Rica Rentista Residency: US$2,500 a Month or US$60,000 Deposit (2026)",
"Rentista residency in Costa Rica", "Costa Rica's rentista residency in 2026: proving US$2,500 a month for two years or depositing US$60,000, what income counts, dependants, renewals and work rules.",
"Rentista residency is for people who aren't drawing a pension but have reliable income or savings. You qualify by proving stable income of at least US$2,500 a month guaranteed for two years, usually through a bank letter, or by depositing US$60,000 in a Costa Rican bank to be drawn down over two years. The amount covers you and your dependants.",
[("Income route", "US$2,500/month for 2 years"), ("Deposit route", "US$60,000 in a Costa Rican bank"), ("Covers", "Applicant and dependants"), ("Work", "No local employment")],
"""
<h2 id="routes">Two ways to qualify</h2>
<p><strong>Income letter:</strong> a letter from a recognised bank or financial institution certifying that you'll receive at least US$2,500 a month for at least two years, from sources such as investments or rental income.</p>
<p><strong>Deposit:</strong> placing US$60,000 in a Costa Rican bank, which releases the money to you monthly over two years. This is the route many younger early retirees use. At renewal, you must qualify again.</p>

<h2 id="rules">Rules</h2>
<ul>
<li>You can't work as an employee in Costa Rica, but you can usually own a business and earn foreign income.</li>
<li>Join the Caja once approved and keep contributions current.</li>
<li>Renew every two years; after three years, apply for <a href="/residency/permanent-residency-and-citizenship/">permanent residency</a>.</li>
</ul>
""" + wise_box(),
[SRC_RT_RES, ("Golden Harbors: Costa Rica rentista visa 2026", "https://goldenharbors.com/articles/costa-rica-rentista-visa"), SRC_DGME],
["/residency/residency-options/", "/money/moving-money/", "/residency/pensionado/"],
[("Can I use savings for Costa Rica residency?", "Yes, through rentista: deposit US$60,000 in a Costa Rican bank, which is paid back to you over two years."),
 ("Does rentista cover my family?", "Yes. The US$2,500 a month or US$60,000 deposit covers the applicant and dependants.")]),

pg("/residency/inversionista/", RS, "Costa Rica Investor Residency (Inversionista): US$150,000 Rules (2026)",
"Investor residency (inversionista) in Costa Rica", "Costa Rica's inversionista residency in 2026: the US$150,000 threshold, qualifying investments such as property, fees, and what changed with Law 9996.",
"Inversionista residency lets you qualify by investing at least US$150,000 in Costa Rica, for example in titled real estate, shares in a Costa Rican company or a productive business. The threshold was cut from US$200,000 to US$150,000 by a 2023 decree, and it was not affected when Law 9996's tax incentives closed in July 2026. Like the other categories, it's temporary residency at first.",
[("Minimum investment", "US$150,000"), ("Common choice", "Titled property"), ("Extra government fee", "US$200 for investor files"), ("Status", "Temporary, then permanent after 3 years")],
"""
<h2 id="investments">What counts</h2>
<ul>
<li><strong>Real estate:</strong> titled property registered in your name (or a company you own) worth at least US$150,000 by its registered value. Maritime-zone concessions are handled differently; see <a href="/moving/maritime-zone/">the maritime zone</a>.</li>
<li><strong>Shares or securities</strong> in Costa Rican companies, and certain productive or tourism projects.</li>
</ul>
<p>Proof usually includes registry certificates, appraisals and evidence of where the money came from.</p>

<h2 id="property">Buying property for residency</h2>
<p>If you plan to qualify through property, buy with residency in mind: make sure the registered value supports the threshold and the title is clean. See <a href="/moving/buying-property/">buying property</a>.</p>

<h2 id="incentives">After Law 9996</h2>
<p>Until 14 July 2026, Law 9996 gave new residents tax breaks on household goods, cars and property transfer tax. Those incentives closed to new applicants, but the US$150,000 threshold stands.</p>
""",
[SRC_RT_RES, ("Global Investments: Costa Rica investor and rentista residency 2026", "https://www.globalinvestments.net/citizenship/costa-rica-residency-investment"), SRC_DGME],
["/moving/buying-property/", "/residency/residency-options/", "/residency/permanent-residency-and-citizenship/"],
[("How much do you need to invest for Costa Rica residency?", "At least US$150,000 in qualifying assets such as titled property or shares in a Costa Rican company."),
 ("Can I buy a house to get residency in Costa Rica?", "Yes, titled property worth at least US$150,000 by its registered value can qualify you for inversionista residency.")]),

pg("/residency/digital-nomad-visa/", RS, "Costa Rica Digital Nomad Visa 2026: Income, Taxes and Limits",
"Costa Rica's digital nomad visa", "Costa Rica's digital nomad stay in 2026: US$3,000 a month income (US$4,000 with family), health insurance, tax exemption, one-year term and why it doesn't lead to residency.",
"Costa Rica's digital nomad stay, created by Law 10008 in 2021, lets remote workers and freelancers earning from outside Costa Rica live there for a year, renewable once. You need income of at least US$3,000 a month, or US$4,000 with dependants, and health insurance for your stay. Foreign income is exempt from Costa Rican income tax. It isn't residency, though, and time on it doesn't count towards permanent residency.",
[("Income", "US$3,000/month; US$4,000 with family"), ("Term", "1 year, renewable once"), ("Application fee", "About US$100"), ("Counts towards permanent residency", "No")],
"""
<h2 id="requirements">Requirements</h2>
<ul>
<li>Income of at least US$3,000 a month (US$4,000 with family) from employers or clients outside Costa Rica, usually shown with bank statements.</li>
<li>Health insurance covering your whole stay.</li>
<li>A passport and the online application, with the fee.</li>
</ul>

<h2 id="benefits">Benefits</h2>
<ul>
<li>No Costa Rican income tax on your foreign-source income.</li>
<li>You can drive on your foreign licence and open a local bank account.</li>
<li>Equipment you bring for work is exempt from import duty.</li>
</ul>

<h2 id="limits">Limits</h2>
<p>The extension requires at least 180 days in Costa Rica in the first year. Because it isn't residency, it builds nothing towards permanent residency. If you plan to stay long term, consider <a href="/residency/rentista/">rentista</a> instead.</p>
""" + health_box(),
[SRC_RT_NOMAD, SRC_RT_RES, ("Golden Harbors: Costa Rica digital nomad visa 2026", "https://goldenharbors.com/articles/costa-rica-digital-nomad-visa")],
["/residency/residency-options/", "/healthcare/private-health-insurance/", "/residency/rentista/"],
[("How much income do you need for the Costa Rica digital nomad visa?", "At least US$3,000 a month, or US$4,000 a month if you bring dependants, from sources outside Costa Rica."),
 ("Does the digital nomad visa lead to permanent residency in Costa Rica?", "No. It's a special stay, not residency. To work towards permanent residency, switch to a temporary residency category.")]),

pg("/residency/residency-documents/", RS, "Costa Rica Residency Documents: Apostilles, Police Checks and Translations",
"Documents for Costa Rica residency", "Which documents you need for Costa Rica residency: birth and marriage certificates, police record checks, income proof, apostilles, official translation and fingerprints.",
"The paperwork is the slowest part of getting Costa Rican residency. Most applicants need a birth certificate, a marriage certificate if applicable, a police record check, and proof of income or investment, all recent, apostilled in the country that issued them, and then translated into Spanish by an official translator in Costa Rica. Your lawyer will give you the exact list for your route.",
[("Apostille", "In the issuing country"), ("Translation", "Official translator in Costa Rica"), ("Police check", "Recent; check validity window"), ("Fingerprints", "Taken in Costa Rica")],
"""
<h2 id="list">Typical documents</h2>
<ul>
<li>Passport (copies of every page).</li>
<li>Birth certificate, and marriage certificate for a spouse applying as a dependant.</li>
<li>Police record check from your country of residence.</li>
<li>Proof of qualifying income or investment.</li>
<li>Consular registration and passport photos as required.</li>
</ul>

<h2 id="apostille">Apostilles</h2>
<p>Each document must be apostilled by the competent authority in the country that issued it. Canada joined the Apostille Convention in 2024, which simplified this for Canadians. In the US, apostilles come from the state where the document was issued (federal documents from the State Department).</p>

<h2 id="timing">Timing</h2>
<p>Documents usually have a validity window, often a few months, so order them in the right sequence. Order police checks last.</p>

<h2 id="translation">Translation</h2>
<p>Documents in English must be translated by an official translator authorised by Costa Rica's foreign ministry. Your lawyer can arrange this.</p>
""",
[SRC_DGME, ("Global Affairs Canada: Apostille Convention", "https://www.international.gc.ca/gac-amc/about-a_propos/services/authentication-authentification/apostille-convention.aspx?lang=eng"), SRC_RT_RES2],
["/residency/residency-options/", "/residency/dimex-card-and-renewals/", "/getting-started/start-here/"],
[("Do I need an apostille for Costa Rica residency?", "Yes. Foreign documents must be apostilled in the issuing country and then officially translated into Spanish."),
 ("How long are documents valid for Costa Rica residency?", "Many must be recent, often within a few months. Ask your lawyer for the current validity windows before ordering.")]),

pg("/residency/dimex-card-and-renewals/", RS, "DIMEX Card and Residency Renewals in Costa Rica",
"The DIMEX card and renewing residency", "How Costa Rica's DIMEX residency card works: getting it through Banco de Costa Rica, fees, renewing temporary residency every two years and the Caja requirement.",
"The DIMEX (Documento de Identidad Migratorio para Extranjeros) is your Costa Rican residency ID card. Once residency is approved, you book an appointment through Banco de Costa Rica, pay the card fees and have it delivered or collect it. Temporary residency is renewed every two years, and every renewal checks that your Caja contributions are up to date.",
[("Card fee", "About US$128 + US$15 commission"), ("Delivery", "Via Correos, about ₡5,200"), ("Temporary term", "Up to 2 years"), ("Late renewal", "US$3 per month of delay")],
"""
<h2 id="getting">Getting your DIMEX</h2>
<p>After approval, you pay the residency fees, book a DIMEX appointment through Banco de Costa Rica, and attend for photos and fingerprints. Keep your approval resolution and receipts with you until the card arrives.</p>

<h2 id="renewal">Renewals</h2>
<ul>
<li>Start renewing before the card expires; late renewals carry a fine of US$3 per month.</li>
<li>Show that you still qualify, for example continued pension or income.</li>
<li>Show Caja contributions are up to date.</li>
<li>Pay the US$25 migration social fund charge and the card fee again.</li>
</ul>

<h2 id="permanent">After three years</h2>
<p>Once you've held temporary residency for three years, you can apply for <a href="/residency/permanent-residency-and-citizenship/">permanent residency</a>.</p>
""",
[SRC_RT_RES, ("Banco de Costa Rica", "https://www.bancobcr.com/"), SRC_DGME],
["/residency/permanent-residency-and-citizenship/", "/healthcare/the-caja/", "/residency/residency-documents/"],
[("What is a DIMEX card?", "Costa Rica's residency ID card for foreigners, issued after your residency is approved."),
 ("How often do I renew Costa Rican residency?", "Temporary residency is usually renewed every two years. Permanent residency cards are renewed less often.")]),

pg("/residency/permanent-residency-and-citizenship/", RS, "Permanent Residency and Citizenship in Costa Rica",
"Permanent residency and citizenship in Costa Rica", "How to move from temporary to permanent residency in Costa Rica after three years, what changes, and the path to citizenship after seven years.",
"After three consecutive years of temporary residency, you can apply for permanent residency in Costa Rica. Permanent residency has no income test, lets you work freely, and has lighter presence requirements. Citizenship by naturalisation is generally possible after seven years of residency, or five for Latin American and Spanish nationals, with Spanish and civics exams.",
[("Permanent residency", "After 3 years of temporary"), ("Income test", "None for permanent"), ("Work", "Allowed for permanent residents"), ("Citizenship", "Usually after 7 years")],
"""
<h2 id="permanent">Applying for permanent residency</h2>
<p>You apply through the immigration authority with updated documents, including a new police check and proof of Caja contributions. Approval converts you to permanent status, often with a longer DIMEX validity.</p>

<h2 id="benefits">What changes</h2>
<ul>
<li>No need to keep proving income.</li>
<li>Freedom to work for Costa Rican employers.</li>
<li>Caja membership continues to be required.</li>
</ul>

<h2 id="citizenship">Citizenship</h2>
<p>Naturalisation generally requires seven years of residency (five for nationals of Latin American countries and Spain), passing Spanish and Costa Rican history and civics exams, and showing good conduct. Check whether your home country allows dual citizenship.</p>
""",
[SRC_RT_PR, ("Expat.com: Permanent residency in Costa Rica", "https://www.expat.com/en/guide/central-america/costa-rica/37131-permanent-residency-in-costa-rica-how-to-apply-and-what-to-expect.html"), SRC_DGME],
["/residency/dimex-card-and-renewals/", "/residency/residency-options/", "/healthcare/the-caja/"],
[("How long until permanent residency in Costa Rica?", "You can apply after three consecutive years of temporary residency."),
 ("Can permanent residents work in Costa Rica?", "Yes. Permanent residents can work for Costa Rican employers, unlike most temporary residents.")]),

pg("/residency/drivers-licence/", RS, "Getting a Costa Rican Driver's Licence as an Expat",
"Driver's licences for expats in Costa Rica", "Driving in Costa Rica on a foreign licence and how residents convert (homologate) it at COSEVI: the 2024 law change, the medical certificate and what to bring.",
"Since a 2024 law change, tourists can drive on a valid foreign licence for their whole authorised stay, up to 180 days. Once you become a resident, you're expected to get a Costa Rican licence by homologating (converting) your home licence at COSEVI, the road safety council, which usually doesn't require a driving test if your licence is valid.",
[("Tourists", "Foreign licence valid for authorised stay, up to 180 days"), ("Residents", "Convert at COSEVI"), ("Needed", "Medical certificate (dictamen)"), ("Driving test", "Usually not for valid licences")],
"""
<h2 id="tourists">On a tourist stay</h2>
<p>Law 10591 (December 2024) changed the traffic law so a foreign licence is valid for the whole authorised stay stamped in your passport, up to 180 days. Carry your passport with the entry stamp.</p>

<h2 id="convert">Converting as a resident</h2>
<ol>
<li>Get a digital medical certificate (<em>dictamen médico</em>) from an authorised doctor.</li>
<li>Book an appointment with COSEVI.</li>
<li>Bring your DIMEX, valid foreign licence and the required fee.</li>
</ol>
<p>Rules and appointment systems change, so check COSEVI's current requirements.</p>
""",
[SRC_TT_DRIVE, ("COSEVI: Consejo de Seguridad Vial", "https://www.csv.go.cr/"), ("Ecija: Getting your driver's licence in Costa Rica", "https://www.ecija.com/en/news-and-insights/getting-your-drivers-license-in-costa-rica/")],
["/moving/bringing-a-car/", "/residency/dimex-card-and-renewals/", "/getting-started/first-30-days/"],
[("Can I drive in Costa Rica with a Canadian or US licence?", "Yes, as a tourist for your authorised stay, up to 180 days. Residents should convert to a Costa Rican licence."),
 ("Do I need a driving test for a Costa Rican licence?", "Usually not, if you're converting a valid foreign licence. You'll need a medical certificate.")]),
]
