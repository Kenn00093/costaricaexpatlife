"""Costa Rica Expat Life: Money (6) and Healthcare (3)."""
from insurance import insurance_table
from helpers import *  # noqa: F401,F403
from content1 import pg

MO = "Money"
HC = "Healthcare"

PAGES2 = [
pg("/money/cost-of-living/", MO, "Cost of Living in Costa Rica 2026: Real Monthly Budgets for Expats",
"Cost of living in Costa Rica", "What it costs to live in Costa Rica in 2026: rent, groceries, utilities, Caja, cars and sample monthly budgets for singles and couples, after the colón's strong rise.",
"Costa Rica is no longer a cheap place to retire. Many couples spend about US$2,500–4,000 a month for a comfortable life, more in Guanacaste beach towns or with a large rental, and less in a modest Central Valley town. The colón's 11% rise against the dollar in 2026 pushed costs up for anyone living on dollar income, and Costa Rica now ranks among Latin America's most expensive places to retire in dollar terms.",
[("Comfortable couple", "Often US$2,500–4,000/month"), ("Exchange rate", "About ₡440–450 per US$ (Dec 2026)"), ("Pricier areas", "Guanacaste beaches, Escazú"), ("Cheaper areas", "Smaller Central Valley towns")],
"""
<h2 id="currency">Why costs rose in 2026</h2>
<p>Most local prices are set in colones. The US dollar began 2026 at about ₡497 and fell to about ₡440–450 by December, its lowest level since 2004. A pension of US$2,000 buys about 11% fewer colones than at the start of the year.</p>

<h2 id="budget">Typical monthly costs for a couple</h2>
<ul>
<li><strong>Rent:</strong> about US$800–1,500 for a two-bedroom home in a Central Valley town; more in Escazú, Santa Ana and beach towns.</li>
<li><strong>Groceries:</strong> about US$500–800; imported brands cost much more than local products.</li>
<li><strong>Electricity, water, internet and phones:</strong> about US$120–300, more with air conditioning on the coast.</li>
<li><strong>Caja contributions:</strong> a percentage of the income the Caja assesses; see <a href="/healthcare/the-caja/">the Caja</a>.</li>
<li><strong>Private health insurance:</strong> varies widely with age.</li>
<li><strong>Transport:</strong> cars are expensive to buy and the annual <em>marchamo</em> is based on value; buses and Uber are cheap.</li>
</ul>

<h2 id="save">Keeping costs down</h2>
<ul>
<li>Buy local produce at the weekly <em>feria</em> (farmers' market).</li>
<li>Choose the Central Valley over the beach if the budget is tight; you'll also need less air conditioning.</li>
<li>Move money efficiently and convert when rates are favourable. See <a href="/money/moving-money/">moving money</a>.</li>
</ul>
""" + wise_box(),
[SRC_FX, SRC_RT_LATAM, ("Tico Times: Central Bank record dollar purchases (Dec 2026)", "https://ticotimes.net/2026/12/06/costa-rica-central-bank-record-dollar-purchases-2026")],
["/money/moving-money/", "/where-to-live/compared/", "/healthcare/the-caja/"],
[("How much do you need to retire in Costa Rica?", "Many couples spend US$2,500–4,000 a month for a comfortable life, depending on area and housing. Budget generously given the strong colón."),
 ("Is Costa Rica cheaper than the US or Canada?", "Usually cheaper than major North American cities for housing and healthcare, but cars, electronics and imported goods are often more expensive.")]),

pg("/money/banking/", MO, "Banking in Costa Rica for Expats: Opening an Account and SINPE Móvil",
"Banking in Costa Rica for expats", "How expats bank in Costa Rica: the main banks, what you need to open an account, source-of-funds checks, dollar and colón accounts, and SINPE Móvil.",
"Having a Costa Rican bank account makes daily life much easier, especially for SINPE Móvil, the instant phone-number payment system that most businesses and individuals use. Banks are strict about anti-money-laundering rules, though, so expect to provide proof of income and source of funds, and be patient: opening an account can take several visits.",
[("State banks", "Banco Nacional, Banco de Costa Rica"), ("Private banks", "BAC and others"), ("Accounts", "Colones and US dollars"), ("Payments", "SINPE Móvil")],
"""
<h2 id="banks">The main banks</h2>
<p>Banco Nacional (BN) and Banco de Costa Rica (BCR) are state-owned and have the widest branch networks; BCR also handles DIMEX appointments. Private banks such as BAC Credomatic are popular with expats for their online banking. Most banks offer accounts in both colones and US dollars.</p>

<h2 id="opening">Opening an account</h2>
<ul>
<li>Passport or DIMEX.</li>
<li>Proof of income or source of funds (pension letter, bank statements).</li>
<li>Sometimes a reference letter from your home bank and proof of address in Costa Rica.</li>
</ul>
<p>Residents usually find it easier. Some banks limit what non-residents can open.</p>

<h2 id="sinpe">SINPE Móvil</h2>
<p>Linked to your phone number, SINPE Móvil lets you pay shops, tradespeople and friends instantly. It's so common that some small businesses prefer it to cards.</p>

<h2 id="home">Keep your home accounts</h2>
<p>Keep at least one account and card at home for pensions and online services, and use a low-cost transfer service to move money. See <a href="/money/moving-money/">moving money</a>.</p>
""" + wise_box(),
[SRC_BCCR, ("Banco Nacional de Costa Rica", "https://www.bncr.fi.cr/"), ("Banco de Costa Rica", "https://www.bancobcr.com/")],
["/money/moving-money/", "/getting-started/first-30-days/", "/money/cost-of-living/"],
[("Can a foreigner open a bank account in Costa Rica?", "Yes, but expect strict document checks. Residents usually find it easier than tourists."),
 ("Do I need a Costa Rican bank account?", "It's not legally required, but it makes paying bills, rent and services much easier, especially through SINPE Móvil.")]),

pg("/money/moving-money/", MO, "Moving Money to Costa Rica: Transfers, Exchange Rates and Large Sums",
"Moving money to Costa Rica", "How to move money to Costa Rica: everyday transfers, converting dollars to colones, sending large sums for property, and avoiding high bank fees.",
"Most expats keep income at home and transfer money to Costa Rica monthly, converting to colones when they need to. Bank wires are slow and expensive; specialist transfer services are usually cheaper and show the full cost up front. For large sums, such as a property purchase, plan the transfer in advance with your lawyer and bank so the funds clear compliance checks.",
[("Everyday transfers", "Specialist services usually cheapest"), ("Conversion", "Dollars to colones at banks or SINPE"), ("Large sums", "Plan for compliance checks"), ("Rate source", "Central Bank reference rate")],
"""
<h2 id="everyday">Everyday transfers</h2>
<p>Compare the exchange rate and fees, not just the transfer fee. Services such as Wise show the total cost before you send. Many expats keep a US-dollar account in Costa Rica and convert to colones as needed.</p>

<h2 id="large">Large sums</h2>
<ul>
<li>Tell your Costa Rican bank in advance and have source-of-funds documents ready.</li>
<li>For property purchases, money is often sent to a regulated escrow or your lawyer's trust account; confirm instructions by phone to avoid wire fraud.</li>
</ul>

<h2 id="rate">Exchange rate risk</h2>
<p>The colón strengthened about 11% against the dollar in 2026. If you plan to buy in colones, consider converting in stages.</p>
""" + wise_box(),
[SRC_BCCR, SRC_FX, SRC_TT_PROP],
["/money/banking/", "/moving/buying-property/", "/money/cost-of-living/"],
[("What is the cheapest way to send money to Costa Rica?", "Specialist transfer services are usually cheaper than bank wires. Compare the exchange rate and total fees before sending."),
 ("Should I keep money in dollars or colones in Costa Rica?", "Many expats hold dollars and convert as needed. The colón's strength in 2026 shows how much rates can move.")]),

pg("/money/taxes-in-costa-rica/", MO, "Taxes in Costa Rica for Expats: Territorial Income Tax, Property and More",
"Taxes in Costa Rica for expats", "How Costa Rica taxes expats: the territorial income tax system, property tax, the luxury home tax, capital gains, VAT and corporate filings.",
"Costa Rica has a territorial tax system: it generally taxes only income earned in Costa Rica, so a foreign pension or investment income is usually not taxed there. Residents do pay local taxes such as the 0.25% annual property tax, the separate luxury home tax on high-value homes, 13% VAT on most purchases and capital gains tax on certain property sales.",
[("Income tax", "Territorial: Costa Rican-source income"), ("Property tax", "0.25% of registered value a year"), ("Luxury home tax", "2026 threshold ₡143 million; due 15 Jan"), ("VAT", "13%")],
"""
<h2 id="income">Income tax</h2>
<p>Costa Rican-source income, such as local employment, local business profits or rent from Costa Rican property, is taxed. Foreign pensions and investment income are generally not, though the rules on some passive income have been debated, so get advice if your situation is complex.</p>

<h2 id="property">Property taxes</h2>
<ul>
<li><strong>Municipal property tax:</strong> 0.25% of the registered value, paid to the municipality. Owners file a value declaration every five years.</li>
<li><strong>Luxury home tax (impuesto solidario):</strong> applies to homes above a threshold (₡143 million in 2026), declared and paid by 15 January each year.</li>
<li><strong>Transfer tax:</strong> 1.5% on purchases, plus registry and notary costs.</li>
<li><strong>Capital gains:</strong> generally 15% of the gain on property sales, with a main-home exemption.</li>
</ul>

<h2 id="corporate">If you hold property in a company</h2>
<p>Corporations have annual tax and beneficial-ownership filings. Ask your lawyer whether a company makes sense for you.</p>

<h2 id="home">Taxes at home</h2>
<p>Americans are taxed on worldwide income wherever they live; Canadians may become non-residents. See <a href="/money/taxes-at-home/">taxes at home</a>.</p>
""",
[SRC_RT_TAX, SRC_RT_PROP, SRC_TT_LUX, SRC_HACIENDA],
["/money/taxes-at-home/", "/moving/buying-property/", "/money/retiring-on-a-pension/"],
[("Does Costa Rica tax foreign pensions?", "Generally no. Costa Rica's territorial system taxes Costa Rican-source income."),
 ("What is the property tax in Costa Rica?", "0.25% a year of the registered value, plus a separate luxury home tax on homes above the annual threshold.")]),

pg("/money/taxes-at-home/", MO, "Taxes at Home When You Move to Costa Rica: Canadians and Americans",
"Taxes at home for Canadians and Americans in Costa Rica", "What moving to Costa Rica means for taxes at home: US citizenship-based taxation, FBAR and the foreign earned income exclusion, and Canadian non-residency and departure tax.",
"Moving to Costa Rica doesn't end your tax obligations at home. Americans remain taxable on worldwide income and must keep filing returns and reporting foreign accounts. Canadians may be able to become non-residents for tax purposes, but leaving triggers rules such as the departure tax, and pensions and RRSPs are taxed differently once you're a non-resident.",
[("US citizens", "File every year, worldwide income"), ("Foreign accounts", "FBAR if over US$10,000 total"), ("Canadians", "Residency depends on ties"), ("Advice", "Use a cross-border tax specialist")],
"""
<h2 id="us">Americans</h2>
<ul>
<li>File a US return every year; Social Security and other US-source income remain taxable.</li>
<li>Report foreign bank accounts on an FBAR if the combined balance exceeds US$10,000 at any time in the year.</li>
<li>If you earn foreign income, the foreign earned income exclusion or foreign tax credits may apply.</li>
</ul>

<h2 id="canada">Canadians</h2>
<ul>
<li>Tax residency depends on your ties to Canada: home, spouse, dependants, and secondary ties such as accounts and provincial health cover.</li>
<li>Becoming a non-resident can trigger a deemed disposition (departure tax) on some assets.</li>
<li>CPP, OAS and RRSP withdrawals are subject to non-resident withholding.</li>
<li>Check your provincial health plan's rules on absence.</li>
</ul>
<p>Rules are complex and personal; use a cross-border tax professional.</p>
""",
[SRC_IRS, SRC_CRA, ("FinCEN: Report of Foreign Bank and Financial Accounts (FBAR)", "https://www.fincen.gov/report-foreign-bank-and-financial-accounts")],
["/money/taxes-in-costa-rica/", "/money/retiring-on-a-pension/", "/money/banking/"],
[("Do I still pay US taxes if I live in Costa Rica?", "US citizens must file every year and may owe tax on worldwide income, though exclusions and credits can reduce it."),
 ("Can Canadians stop paying Canadian tax by moving to Costa Rica?", "Possibly, by becoming a non-resident, which depends on cutting significant ties. Departure tax and withholding on pensions still apply.")]),

pg("/money/retiring-on-a-pension/", MO, "Retiring in Costa Rica on a Pension: Budget, Residency and Taxes",
"Retiring in Costa Rica on a pension", "How retiring in Costa Rica works on a pension: qualifying for pensionado residency, making the budget work with a strong colón, the Caja and tax at home.",
"A pension of at least US$1,000 a month qualifies you for pensionado residency, but living comfortably usually takes more. Most retirees combine a government pension with savings or a private pension, join the Caja, add private insurance, and keep a buffer for exchange-rate swings, which were large in 2026.",
[("Residency minimum", "US$1,000/month lifetime pension"), ("Comfortable budget", "Often US$2,500–4,000 for a couple"), ("Tax in Costa Rica", "Foreign pensions generally not taxed"), ("Health", "Caja + private")],
"""
<h2 id="budget">Making the numbers work</h2>
<p>Start with <a href="/money/cost-of-living/">the cost of living</a>, then add health insurance, travel home and a buffer of 10–20% for currency moves.</p>

<h2 id="residency">Residency</h2>
<p>See <a href="/residency/pensionado/">pensionado residency</a>. A spouse is covered by one qualifying pension.</p>

<h2 id="health">Healthcare</h2>
<p>Residents join the Caja. Many retirees also keep private insurance or pay cash for private specialists. See <a href="/healthcare/the-caja/">the Caja</a> and <a href="/healthcare/private-health-insurance/">private insurance</a>.</p>

<h2 id="tax">Tax</h2>
<p>Foreign pensions generally aren't taxed in Costa Rica, but your home country may still tax them. See <a href="/money/taxes-at-home/">taxes at home</a>.</p>
""" + wise_box(),
[SRC_RT_RES, SRC_RT_TAX, SRC_FX],
["/residency/pensionado/", "/money/cost-of-living/", "/healthcare/the-caja/"],
[("Can I retire in Costa Rica on Social Security alone?", "If it's at least US$1,000 a month you can qualify for residency, but most people need more to live comfortably, especially with the strong colón."),
 ("Is my pension taxed in Costa Rica?", "Generally not, because Costa Rica taxes Costa Rican-source income. Your home country may still tax it.")]),

# ---------------------------------------------------------------- HEALTHCARE
pg("/healthcare/the-caja/", HC, "The Caja (CCSS) for Expats: How Costa Rica's Public Healthcare Works",
"The Caja: public healthcare for expat residents", "How Costa Rica's public health system, the Caja (CCSS), works for expat residents: compulsory membership, how contributions are calculated, EBAIS clinics, waits and renewals.",
"The Caja Costarricense de Seguro Social (CCSS), known as the Caja, runs Costa Rica's universal public health system. Every legal resident must join, and contributions must be up to date to renew residency. Most pensionado, rentista and investor residents join as voluntary insured members and pay a percentage of an income the Caja assesses. The system covers everything from local clinics to major hospitals, but waits for specialists and surgery can be long.",
[("Membership", "Compulsory for residents"), ("Rate", "About 7–19% of assessed income"), ("2026 minimum base", "₡346,789/month (about US$767)"), ("Needed for", "Every residency renewal")],
"""
<h2 id="join">Joining</h2>
<p>Once your residency is approved, register at the Caja with your resolution and passport or DIMEX. The Caja classifies you (usually as a voluntary insured member) and sets the income it will use. Contributions run from about 7% to 19% of that assessed income; many residents pay roughly 11%. A spouse and dependants can usually be added.</p>

<h2 id="how">How care works</h2>
<ul>
<li><strong>EBAIS:</strong> your local primary-care clinic, assigned by address.</li>
<li><strong>Clinics and hospitals:</strong> referrals move you up to specialist clinics and regional or national hospitals.</li>
<li><strong>Medicines:</strong> prescribed medicines from the Caja's list are provided.</li>
</ul>

<h2 id="waits">Waits and how expats cope</h2>
<p>Emergency care is good, but waits for specialists and non-urgent surgery can be months. Many expats use the Caja for prescriptions and serious care and pay privately or use insurance for faster appointments. See <a href="/healthcare/private-health-insurance/">private insurance</a>.</p>
""",
[SRC_RT_HEALTH, SRC_CCSS, ("Ecija: Caja vs private insurance for expats (July 2026)", "https://www.ecija.com/en/news-and-insights/caja-vs-private-insurance-healthcare-options-for-expats/"), SRC_RT_RES],
["/healthcare/private-health-insurance/", "/healthcare/hospitals/", "/residency/dimex-card-and-renewals/"],
[("Is the Caja mandatory for expats in Costa Rica?", "Yes, for legal residents. Contributions must be current to renew residency."),
 ("How much does the Caja cost for a retiree?", "It's a percentage of the income the Caja assesses, often around 11%, with a minimum base income set each year.")]),

pg("/healthcare/private-health-insurance/", HC, "Private Health Insurance in Costa Rica for Expats",
"Private health insurance in Costa Rica", "Private health insurance options for expats in Costa Rica: INS local plans, international policies, age limits, pre-existing conditions and paying cash.",
"Many expats in Costa Rica combine the Caja with private health insurance, so they can see specialists quickly and use private hospitals. Options include local plans from INS (the state insurer) and other Costa Rican insurers, and international health plans that also cover you when you travel. Age limits and pre-existing condition rules vary a lot, so compare carefully.",
[("Local insurer", "INS and private Costa Rican insurers"), ("International plans", "Cover travel too"), ("Watch for", "Age limits, pre-existing exclusions"), ("Alternative", "Pay cash for private care")],
"""
<h2 id="options">Options</h2>
<ul>
<li><strong>Local plans:</strong> often cheaper, but may have age caps for new members and limited cover outside Costa Rica.</li>
<li><strong>International plans:</strong> more expensive, but cover you at home and while travelling, and some accept older applicants.</li>
<li><strong>Paying cash:</strong> private consultations and tests are reasonably priced; some expats self-insure for routine care and insure only for major events.</li>
</ul>

<h2 id="tips">Tips</h2>
<ul>
<li>Apply before you move, while your health history is clean.</li>
<li>Check which private hospitals are in-network near where you'll live.</li>
<li>For the digital nomad stay, you need insurance for your whole stay.</li>
</ul>

<h2 id="compare">International and travel options compared</h2>
<p>The first two suit scouting trips and your first months. The last two are for living in Costa Rica.</p>
""" + insurance_table("moving to Costa Rica") + """
<p>Read the exclusions for pre-existing conditions carefully before you buy.</p>
""",
[SRC_RT_HEALTH, ("Instituto Nacional de Seguros (INS)", "https://www.grupoins.com/"), ("Ecija: Caja vs private insurance (July 2026)", "https://www.ecija.com/en/news-and-insights/caja-vs-private-insurance-healthcare-options-for-expats/")],
["/healthcare/the-caja/", "/healthcare/hospitals/", "/residency/digital-nomad-visa/"],
[("Do I need private health insurance in Costa Rica?", "It's not required for residents, who must join the Caja, but many expats add it for faster specialist care and private hospitals."),
 ("Can I get health insurance in Costa Rica over 70?", "Some international plans accept older applicants; local plans often have age caps for new members. Compare before you move.")]),

pg("/healthcare/hospitals/", HC, "Hospitals in Costa Rica for Expats: Private and Public Options by Region",
"Hospitals in Costa Rica", "The main private and public hospitals in Costa Rica for expats: CIMA, Clínica Bíblica and Hospital Metropolitano in the Central Valley, and options in Guanacaste and other regions.",
"Costa Rica's best private hospitals are in the Central Valley, around San José and Escazú, which is one reason so many expats live there. Guanacaste and other regions have smaller private hospitals and Caja hospitals, and serious cases are often transferred to the capital. When choosing where to live, check how far you'd be from emergency care.",
[("Top private (Central Valley)", "CIMA, Clínica Bíblica, Metropolitano"), ("Guanacaste", "Private and Caja hospitals in Liberia"), ("Emergency", "911"), ("Transfers", "Serious cases often to San José")],
"""
<h2 id="central">Central Valley</h2>
<p>Hospital CIMA in Escazú, Hospital Clínica Bíblica in San José and Hospital Metropolitano (with several sites) are among the best-known private hospitals. Major Caja hospitals include Hospital México and Hospital San Juan de Dios.</p>

<h2 id="regions">Regions</h2>
<ul>
<li><strong>Guanacaste:</strong> private hospitals and clinics in Liberia and near the beaches, plus the Caja's regional hospital in Liberia.</li>
<li><strong>Southern Pacific and Caribbean:</strong> mostly Caja regional hospitals; private specialist care often means travelling.</li>
</ul>
<p>Before choosing where to live, time the drive from home to the nearest emergency department. See <a href="/where-to-live/compared/">where to live</a>.</p>
""" + health_box(),
[SRC_RT_HEALTH, ("Hospital CIMA San José", "https://www.hospitalcima.com/"), ("Hospital Clínica Bíblica", "https://www.clinicabiblica.com/"), SRC_CCSS],
["/healthcare/the-caja/", "/healthcare/private-health-insurance/", "/where-to-live/escazu-and-santa-ana/"],
[("What is the best hospital in Costa Rica?", "Hospital CIMA, Clínica Bíblica and Hospital Metropolitano are among the most used private hospitals, all in the Central Valley."),
 ("Are there good hospitals near the beaches?", "Guanacaste has private hospitals and clinics near Liberia and the main beach towns. Complex care may still mean transfer to San José.")]),
]
