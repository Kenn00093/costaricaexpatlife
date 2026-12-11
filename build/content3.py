"""Costa Rica Expat Life: Where to live (8) and Moving and housing (7)."""
from helpers import *  # noqa: F401,F403
from content1 import pg

WL = "Where to live"
MV = "Moving and housing"

PAGES3 = [
pg("/where-to-live/compared/", WL, "Where to Live in Costa Rica: The Main Expat Areas Compared",
"Where to live in Costa Rica", "The main expat areas in Costa Rica compared: the Central Valley, Escazú and Santa Ana, Atenas and Grecia, Guanacaste, Nosara and Sámara, the Costa Ballena, the Caribbean and Lake Arenal.",
"Where you live in Costa Rica shapes your climate, costs, healthcare access and social life more than anything else. The Central Valley offers spring-like weather and the best hospitals; Guanacaste and the Nicoya Peninsula offer dry-season sunshine and beach life; the Costa Ballena and Caribbean coast are lush, humid and further from big-city services. Most expats should scout at least two very different areas before deciding.",
[("Best healthcare access", "Central Valley"), ("Driest beaches", "Guanacaste"), ("Mild climate", "Atenas, Grecia, San Ramón"), ("Most remote", "Caribbean, southern Pacific")],
"""
<h2 id="areas">The main areas</h2>
<ul>
<li><a href="/where-to-live/escazu-and-santa-ana/">Escazú and Santa Ana</a>: upscale suburbs west of San José, close to top private hospitals and the airport.</li>
<li><a href="/where-to-live/atenas-and-grecia/">Atenas and Grecia</a>: small Central Valley towns with mild weather and strong expat communities.</li>
<li><a href="/where-to-live/lake-arenal-and-san-ramon/">San Ramón and Lake Arenal</a>: cooler, quieter, more rural.</li>
<li><a href="/where-to-live/guanacaste/">Guanacaste</a>: hot and dry beach towns close to Liberia airport.</li>
<li><a href="/where-to-live/nosara-and-samara/">Nosara and Sámara</a>: surf, yoga and small-town beach life on the Nicoya Peninsula.</li>
<li><a href="/where-to-live/costa-ballena/">Costa Ballena</a>: Dominical, Uvita and Ojochal, where rainforest meets the beach.</li>
<li><a href="/where-to-live/caribbean-coast/">Caribbean coast</a>: Puerto Viejo and Cahuita, Afro-Caribbean culture and a slower pace.</li>
</ul>

<h2 id="choose">How to choose</h2>
<ul>
<li><strong>Health:</strong> how far is a private hospital and an emergency department?</li>
<li><strong>Climate:</strong> heat and humidity at the beach versus mild Central Valley weather.</li>
<li><strong>Airport:</strong> SJO for the Central Valley and south, LIR for Guanacaste.</li>
<li><strong>Budget:</strong> beach towns and Escazú cost more.</li>
<li><strong>Community:</strong> some towns have large English-speaking communities, others very few.</li>
</ul>
""",
[SRC_RT_LATAM, SRC_ICT, SRC_RT_HEALTH],
["/getting-started/scouting-trip/", "/money/cost-of-living/", "/healthcare/hospitals/"],
[("Where do most expats live in Costa Rica?", "The Central Valley (Escazú, Santa Ana, Atenas, Grecia), Guanacaste's beach towns and the Costa Ballena are among the most popular areas."),
 ("What is the best area in Costa Rica for retirees?", "Many retirees choose the Central Valley for its mild climate and hospitals. Beach lovers often choose Guanacaste, accepting the heat and higher costs.")]),

pg("/where-to-live/escazu-and-santa-ana/", WL, "Living in Escazú and Santa Ana, Costa Rica: An Expat Guide",
"Living in Escazú and Santa Ana", "Living in Escazú and Santa Ana west of San José: neighbourhoods, hospitals, shopping, schools, traffic, costs and who these suburbs suit.",
"Escazú and neighbouring Santa Ana are Costa Rica's most cosmopolitan suburbs, just west of San José. They offer modern condos and gated communities, international schools, big shopping centres and quick access to Hospital CIMA. The trade-offs are higher prices and some of the worst traffic in the country at peak hours.",
[("Healthcare", "Hospital CIMA nearby"), ("To SJO airport", "About 25–40 min"), ("Costs", "Among the highest in Costa Rica"), ("Suits", "Families, professionals, city lovers")],
"""
<h2 id="life">Daily life</h2>
<p>Expect North American-style shopping, restaurants and services, international schools and plenty of English speakers. The hills above Escazú have cooler air and views of the valley.</p>

<h2 id="downsides">Downsides</h2>
<ul>
<li>Heavy traffic on Route 27 and around San José.</li>
<li>Higher rents and house prices.</li>
<li>Less of a small-town Costa Rican feel.</li>
</ul>
""",
[wiki("Escazú_(canton)", "Wikipedia: Escazú"), wiki("Santa_Ana_(canton)", "Wikipedia: Santa Ana, Costa Rica"), ("Hospital CIMA San José", "https://www.hospitalcima.com/")],
["/where-to-live/compared/", "/healthcare/hospitals/", "/where-to-live/atenas-and-grecia/"],
[("Is Escazú expensive?", "Yes, by Costa Rican standards. It's one of the most expensive areas for rent and property."),
 ("Is Escazú good for families?", "Yes. It has international schools, hospitals and services close by.")]),

pg("/where-to-live/atenas-and-grecia/", WL, "Living in Atenas and Grecia: Central Valley Towns for Expats",
"Living in Atenas and Grecia", "Living in Atenas and Grecia in Costa Rica's Central Valley: climate, costs, healthcare, expat community, getting to the airport and the beach.",
"Atenas and Grecia are small towns in the western Central Valley that have long attracted retirees. Atenas, lower and warmer, is famous for its mild climate; Grecia, a little higher, is a working agricultural town with a pretty church and a bigger local feel. Both are about 30–45 minutes from SJO airport and around 1–1.5 hours from Pacific beaches.",
[("Climate", "Mild, warm days, cool nights"), ("To SJO", "About 30–45 min"), ("To the beach", "About 1–1.5 h"), ("Feel", "Small town, strong expat community")],
"""
<h2 id="atenas">Atenas</h2>
<p>Known for its mild, steady climate and its Saturday farmers' market, Atenas has a well-established expat community and many homes on hillsides with valley views. Air conditioning is rarely needed.</p>

<h2 id="grecia">Grecia</h2>
<p>Grecia is busier and more Costa Rican, with a regional Caja hospital, good shopping and cooler areas up the slopes towards Poás.</p>

<h2 id="considerations">Considerations</h2>
<ul>
<li>A car is useful for hilly roads and rural homes.</li>
<li>Private hospitals are about 30–60 minutes away in the Central Valley.</li>
</ul>
""",
[wiki("Atenas_(canton)", "Wikipedia: Atenas"), wiki("Grecia_(canton)", "Wikipedia: Grecia"), SRC_ICT],
["/where-to-live/compared/", "/where-to-live/escazu-and-santa-ana/", "/where-to-live/lake-arenal-and-san-ramon/"],
[("Is Atenas a good place to retire?", "Many retirees like Atenas for its mild climate, small-town feel and closeness to the airport, hospitals and beaches."),
 ("How far is Grecia from the airport?", "About 30–45 minutes from Juan Santamaría (SJO), depending on traffic.")]),

pg("/where-to-live/guanacaste/", WL, "Living in Guanacaste, Costa Rica: Beach Towns for Expats",
"Living in Guanacaste", "Living in Guanacaste's beach towns: Tamarindo, Playas del Coco, Flamingo and Potrero, Playa Hermosa and more, with climate, costs, healthcare and Liberia airport.",
"Guanacaste, in Costa Rica's north-west, is the country's driest region and its main beach-living area. Towns such as Tamarindo, Playas del Coco, Flamingo and Potrero have large expat communities, plenty of services and easy access to Liberia airport. Costs are high, it's hot, and the dry season can bring water restrictions in some communities.",
[("Airport", "Liberia (LIR)"), ("Climate", "Hot; dry Dec–Apr"), ("Costs", "High for Costa Rica"), ("Healthcare", "Private and Caja hospitals near Liberia")],
"""
<h2 id="towns">Towns</h2>
<ul>
<li><strong>Tamarindo:</strong> busy and international, with restaurants, surf and nightlife.</li>
<li><strong>Playas del Coco and Playa Hermosa:</strong> close to the airport, with calmer beaches nearby.</li>
<li><strong>Flamingo and Potrero:</strong> upscale and quieter, with a marina at Flamingo.</li>
</ul>

<h2 id="considerations">Considerations</h2>
<ul>
<li>Air conditioning raises electricity bills.</li>
<li>Check water supply: ask about the local water association (ASADA) and dry-season reliability.</li>
<li>High season brings crowds and higher prices.</li>
</ul>
""",
[wiki("Guanacaste_Province", "Wikipedia: Guanacaste Province"), SRC_RT_LATAM],
["/where-to-live/compared/", "/where-to-live/nosara-and-samara/", "/moving/buying-property/"],
[("Is Guanacaste a good place to live?", "For beach lovers who handle heat well, yes. It has strong services and an airport, but it's one of the costlier regions."),
 ("Does Guanacaste have water shortages?", "Some communities face dry-season restrictions. Check the property's water source and local ASADA before buying or renting.")]),

pg("/where-to-live/nosara-and-samara/", WL, "Living in Nosara and Sámara on the Nicoya Peninsula",
"Living in Nosara and Sámara", "Living in Nosara and Sámara on the Nicoya Peninsula: surf, yoga and family beach life, roads, costs, schools and healthcare.",
"Nosara and Sámara are neighbouring beach communities on the Nicoya Peninsula with very different feels. Nosara is a protected, forested surf and wellness enclave with high prices and rough roads; Sámara is a relaxed, swimmable bay town on paved roads with a more local atmosphere. The Nicoya Peninsula is also known as one of the world's 'Blue Zones' for longevity.",
[("Nosara", "Surf, yoga, rough roads, pricey"), ("Sámara", "Calm bay, paved roads"), ("Nearest hospital", "Caja hospital in Nicoya"), ("To LIR", "About 2–2.25 h")],
"""
<h2 id="nosara">Nosara</h2>
<p>Homes are hidden in the trees behind Playa Guiones, with strict building rules in the protected areas. Expect gravel roads, dust in the dry season and mud in the wet.</p>

<h2 id="samara">Sámara</h2>
<p>A small town with a calm beach, local restaurants and a mix of Costa Rican and foreign residents.</p>

<h2 id="considerations">Considerations</h2>
<ul>
<li>Healthcare: the regional Caja hospital is in Nicoya; private specialists mean a longer trip.</li>
<li>A 4x4 is useful, especially in Nosara.</li>
</ul>
""",
[wiki("Nosara", "Wikipedia: Nosara"), wiki("Blue_Zone", "Wikipedia: Blue Zone")],
["/where-to-live/guanacaste/", "/where-to-live/compared/", "/healthcare/hospitals/"],
[("Is Nosara expensive to live in?", "Yes. It's one of the priciest areas of Costa Rica for rentals and property."),
 ("Is Sámara good for families?", "Yes. Its calm bay and relaxed town make it popular with families.")]),

pg("/where-to-live/costa-ballena/", WL, "Living in the Costa Ballena: Dominical, Uvita and Ojochal",
"Living on the Costa Ballena", "Living in Dominical, Uvita and Ojochal on Costa Rica's southern Pacific coast: rainforest, beaches, the expat community, rain, healthcare and access.",
"The Costa Ballena, the 'whale coast' between Dominical and Ojochal, combines rainforest-covered hills with long, quiet beaches. It has a lively international community, especially in Uvita and in Ojochal, known for its restaurants. It's lush because it's wet: September to November can be very rainy, and big-city healthcare is several hours away.",
[("Towns", "Dominical, Uvita, Ojochal"), ("To SJO", "About 3.5–4 h"), ("Rainy season", "Heavy, Sep–Nov"), ("Healthcare", "Clinics locally; hospital in Ciudad Cortés")],
"""
<h2 id="towns">Towns</h2>
<ul>
<li><strong>Dominical:</strong> a small surf town.</li>
<li><strong>Uvita:</strong> the commercial centre, with supermarkets, banks and clinics, next to Marino Ballena National Park.</li>
<li><strong>Ojochal:</strong> a quieter community with an international restaurant scene.</li>
</ul>

<h2 id="considerations">Considerations</h2>
<ul>
<li>Hillside homes have views but steep driveways; check access in the rain.</li>
<li>The nearest Caja hospital is in Ciudad Cortés; major private hospitals are in the Central Valley.</li>
<li>Humidity is high, so consider mould-resistant construction and dehumidifiers.</li>
</ul>
""",
[wiki("Uvita", "Wikipedia: Uvita"), wiki("Marino_Ballena_National_Park", "Wikipedia: Marino Ballena National Park")],
["/where-to-live/compared/", "/moving/buying-property/", "/healthcare/hospitals/"],
[("Is Uvita a good place to live?", "Many expats love its nature and community. Be ready for heavy rain in autumn and longer trips for specialist healthcare."),
 ("How far is the Costa Ballena from San José?", "About 3.5–4 hours by road from SJO airport.")]),

pg("/where-to-live/caribbean-coast/", WL, "Living on Costa Rica's Caribbean Coast: Puerto Viejo and Cahuita",
"Living on the Caribbean coast", "Living in Puerto Viejo, Cahuita and the southern Caribbean coast of Costa Rica: culture, climate, costs, healthcare, safety and community.",
"Costa Rica's southern Caribbean coast, around Puerto Viejo and Cahuita, attracts people who want jungle, beaches and a laid-back Afro-Caribbean culture rather than resorts. It's lush and humid with rain spread through the year, prices are generally lower than Guanacaste, and services are more limited, with the nearest major hospital in Limón.",
[("Towns", "Puerto Viejo, Cahuita, Cocles, Punta Uva"), ("Climate", "Humid, rain year-round"), ("Nearest major hospital", "Limón"), ("Feel", "Laid-back, Afro-Caribbean culture")],
"""
<h2 id="life">Life on the coast</h2>
<p>Bicycles are the main way to get around. There's a strong mix of Costa Rican, Afro-Caribbean, Indigenous Bribri and international residents. Internet has improved, making it popular with remote workers.</p>

<h2 id="considerations">Considerations</h2>
<ul>
<li>Humidity and rust: salt air and moisture are hard on homes, cars and electronics.</li>
<li>Healthcare: local clinics, with the regional Caja hospital about an hour away in Limón.</li>
<li>Security: petty theft is a concern; choose secure housing.</li>
</ul>
""",
[wiki("Puerto_Viejo_de_Talamanca", "Wikipedia: Puerto Viejo de Talamanca"), SRC_US],
["/where-to-live/compared/", "/getting-started/is-costa-rica-safe/", "/moving/renting-long-term/"],
[("Is Puerto Viejo a good place to live?", "For people who love nature and a relaxed culture, yes. Services and healthcare are more limited than in the Central Valley."),
 ("Is it cheaper to live on the Caribbean side of Costa Rica?", "Generally yes, compared with Guanacaste beach towns.")]),

pg("/where-to-live/lake-arenal-and-san-ramon/", WL, "Living near Lake Arenal and in San Ramón, Costa Rica",
"Living near Lake Arenal and in San Ramón", "Living in the Lake Arenal area (Nuevo Arenal, Tilarán) and the university town of San Ramón: cooler climates, lower costs, rural life and healthcare access.",
"For a cooler, quieter and often cheaper life, some expats choose the green hills around Lake Arenal or the Central Valley town of San Ramón. Lake Arenal is rural and windy with spectacular views; San Ramón is a lively university town about an hour from SJO with its own Caja hospital and a more traditional Costa Rican feel.",
[("Lake Arenal", "Cool, windy, rural"), ("San Ramón", "University town, about 1 h to SJO"), ("Costs", "Often lower"), ("Spanish", "More useful here")],
"""
<h2 id="arenal">Lake Arenal</h2>
<p>Small communities such as Nuevo Arenal and Tilarán sit above the lake. Expect a rural lifestyle, fewer services and longer drives to hospitals.</p>

<h2 id="san-ramon">San Ramón</h2>
<p>A regional centre with a university campus, a Caja hospital and a weekend farmers' market. It sits on the main highway, making trips to the airport and the Pacific coast straightforward.</p>
""" + spanish_box(),
[wiki("San_Ramón_(canton)", "Wikipedia: San Ramón"), wiki("Lake_Arenal", "Wikipedia: Lake Arenal")],
["/where-to-live/compared/", "/where-to-live/atenas-and-grecia/", "/money/cost-of-living/"],
[("Is San Ramón good for expats?", "It suits people who want a real Costa Rican town with services, lower costs and easy highway access, especially if they speak some Spanish."),
 ("What is the weather like at Lake Arenal?", "Cooler than the coast, often windy and frequently misty or rainy.")]),

# ---------------------------------------------------------------- MOVING AND HOUSING
pg("/moving/shipping-belongings/", MV, "Shipping Belongings to Costa Rica: Containers, Customs and What to Bring",
"Shipping your belongings to Costa Rica", "How to ship household goods to Costa Rica in 2026: containers versus consolidated shipments, customs duties after Law 9996 closed, customs brokers and what to bring or buy locally.",
"Shipping a household to Costa Rica is possible but expensive, and since Law 9996's duty-free shipment for new residents closed to new applicants in July 2026, import duties apply to most used household goods. Many expats now bring only what's personal or hard to replace, and buy furniture and appliances locally.",
[("Options", "Full container, shared container, air freight"), ("Duties", "Apply to most goods after July 2026"), ("Needed", "Customs broker (agente aduanal)"), ("Rule of thumb", "Bring less, buy locally")],
"""
<h2 id="options">Options</h2>
<ul>
<li><strong>Full container (20 or 40 ft):</strong> for a whole household; most expensive.</li>
<li><strong>Consolidated shipment:</strong> share a container; pay for the space you use.</li>
<li><strong>Extra luggage or air freight:</strong> for small, valuable items.</li>
</ul>

<h2 id="customs">Customs</h2>
<p>Costa Rica charges duties and taxes on imported household goods, calculated on value. A licensed customs broker handles clearance; get a quote that includes all duties, port fees and delivery. Keep an inventory with values.</p>

<h2 id="what">What to bring</h2>
<p>Bring personal items, tools you rely on, quality bedding and kitchen items, and specialised gear. Think twice about large furniture and appliances, which may not suit the climate and are available locally.</p>
""",
[SRC_RT_RES, SRC_TT_CAR, ("Servicio Nacional de Aduanas (Customs)", "https://www.hacienda.go.cr/")],
["/moving/bringing-a-car/", "/moving/pets/", "/getting-started/start-here/"],
[("Can I ship my household goods to Costa Rica duty-free?", "Law 9996's duty-free shipment closed to new applicants on 14 July 2026. Most shipments now pay duties and taxes."),
 ("Should I ship furniture to Costa Rica?", "Often it's not worth it. Many expats bring personal items and buy furniture locally.")]),

pg("/moving/pets/", MV, "Moving to Costa Rica with Pets: SENASA Rules for Dogs and Cats",
"Moving to Costa Rica with a dog or cat", "How to bring a dog or cat to Costa Rica: SENASA's health certificate, vet exam within 14 days, parasite treatment within 15 days, rabies vaccination, no quarantine and airline tips.",
"Bringing a dog or cat to Costa Rica is straightforward if you follow the timeline. Your vet must examine the pet and issue an international health certificate within two weeks of departure, treat for internal and external parasites within 15 days, and record a valid rabies vaccination; the certificate is then endorsed by your country's animal health authority. If everything is in order, there's no quarantine.",
[("Vet exam", "Within 14 days of departure"), ("Parasite treatment", "Within 15 days"), ("Rabies", "Valid on arrival"), ("Quarantine", "None if compliant")],
"""
<h2 id="steps">Steps</h2>
<ol>
<li>Microchip your pet and make sure rabies and core vaccines are current.</li>
<li>Within 15 days of travel, have your vet treat for internal and external parasites.</li>
<li>Within 14 days of travel, get the clinical exam and international health certificate.</li>
<li>Have the certificate endorsed by USDA APHIS (US) or CFIA (Canada).</li>
<li>On arrival, SENASA inspects your pet and keeps the original certificate.</li>
</ol>

<h2 id="airlines">Airlines</h2>
<p>Airline rules, crate sizes and summer heat embargoes for pets in the hold often matter more than Costa Rica's rules. Book early and confirm with the airline.</p>
""",
[SRC_RT_PETS, SRC_USDA_PET, SRC_SENASA, ("Embassy of Costa Rica: Bringing your cat or dog", "https://costaricaembassy.com/?p=218073")],
["/moving/shipping-belongings/", "/moving/renting-long-term/", "/getting-started/start-here/"],
[("Is there quarantine for dogs entering Costa Rica?", "No, if the paperwork and treatments meet SENASA's rules."),
 ("Can I bring a pet bird to Costa Rica?", "Costa Rica does not allow the import of pet birds, according to USDA APHIS.")]),

pg("/moving/bringing-a-car/", MV, "Bringing a Car to Costa Rica vs Buying Locally (2026)",
"Bringing a car to Costa Rica, or buying one there", "Should you import a car to Costa Rica? Import taxes of about 52–79%, the end of Law 9996's exemption, the 2026 valuation change, RTV inspection, marchamo and buying locally.",
"Cars are expensive in Costa Rica because of high import taxes: roughly 52% for vehicles under three years old, 64% for four- to five-year-old cars and 79% for older vehicles, calculated on the value including shipping. The Law 9996 exemption that let some new residents import cars tax-free closed in July 2026, and a September 2026 change to how vehicle values are calculated cut used-car imports sharply. For most people, buying locally is simpler.",
[("Import tax, under 3 years", "About 52.29%"), ("4–5 years", "About 63.91%"), ("6+ years", "About 79.03%"), ("Annual costs", "Marchamo + RTV inspection")],
"""
<h2 id="import">Importing</h2>
<p>Taxes are calculated on the vehicle's assessed value plus freight and insurance, and the Ministry of Finance changed its valuation method in September 2026. Add shipping, customs broker fees, the technical inspection and registration. Get a full quote before shipping.</p>

<h2 id="local">Buying locally</h2>
<p>Used cars hold their value in Costa Rica, so prices look high to North Americans. Have any used car checked by an independent mechanic, and use a lawyer or notary for the transfer, which is registered at the National Registry.</p>

<h2 id="annual">Annual costs</h2>
<ul>
<li><strong>Marchamo:</strong> the annual circulation tax and compulsory insurance, due in December, based on the car's value.</li>
<li><strong>RTV:</strong> the technical inspection, usually yearly.</li>
</ul>
""",
[("Costa Rica Law: Importing a car, how much are the taxes", "https://costaricalaw.com/?p=2264"), SRC_TT_CAR, SRC_TT_CARIMP],
["/residency/drivers-licence/", "/moving/shipping-belongings/", "/money/cost-of-living/"],
[("How much is the import tax on cars in Costa Rica?", "Roughly 52% for cars under three years old, 64% for four to five years and 79% for six years or older, on the value including shipping."),
 ("Can new residents still import a car tax-free?", "No. The Law 9996 vehicle exemption closed to new applicants on 14 July 2026.")]),

pg("/moving/renting-long-term/", MV, "Renting Long Term in Costa Rica: Leases, Deposits and Tenant Rights",
"Renting long term in Costa Rica", "How long-term renting works in Costa Rica for expats: finding a rental, prices, deposits, leases in dollars or colones, tenant protections and what to check.",
"Renting is the smart first step for most new arrivals: it lets you learn an area before committing. Long-term rentals are found through local agents, Facebook groups and word of mouth more than big portals. Costa Rica's rental law gives residential tenants significant protections, so read the lease carefully and have a lawyer check it.",
[("Where to look", "Local agents, Facebook groups, word of mouth"), ("Deposit", "Commonly one month"), ("Currency", "Dollars or colones"), ("Law", "Strong tenant protections")],
"""
<h2 id="finding">Finding a rental</h2>
<p>Search once you're on the ground: the best long-term rentals rarely reach international sites. Stay in a furnished short-term rental for a few weeks while you look.</p>

<h2 id="check">What to check</h2>
<ul>
<li>Water source and dry-season reliability; internet options at the address.</li>
<li>Security: bars, alarm, gated community.</li>
<li>Whether utilities, gardening and pool care are included.</li>
<li>Pets allowed?</li>
<li>Rent currency: dollar rents protect you from colón swings if you earn dollars.</li>
</ul>

<h2 id="law">Leases and the law</h2>
<p>Costa Rica's urban and suburban rental law sets rules on lease length, rent increases and evictions. Have a lawyer review the lease before you sign.</p>
""" + mail_box(),
[wiki("Costa_Rica", "Wikipedia: Costa Rica"), SRC_TT_PROP],
["/moving/buying-property/", "/where-to-live/compared/", "/getting-started/first-30-days/"],
[("Should I rent before buying in Costa Rica?", "For most people, yes. Living in an area for a while is the best way to know if it suits you."),
 ("How much is rent in Costa Rica?", "It varies widely: often about US$800–1,500 for a two-bedroom home in a Central Valley town, and more in Escazú and beach towns.")]),

pg("/moving/buying-property/", MV, "Buying Property in Costa Rica as a Foreigner: Process, Costs and Due Diligence",
"Buying property in Costa Rica as a foreigner", "How foreigners buy property in Costa Rica: equal rights outside the maritime zone, title checks at the National Registry, escrow, closing costs, taxes and common pitfalls.",
"Foreigners can buy titled property in Costa Rica with the same rights as citizens, using just a passport. The exception is the maritime zone along the coast. Because there's no national MLS and agents aren't licensed by the state, careful due diligence by an independent lawyer matters: title, survey plan, liens, access, water and permits.",
[("Foreign ownership", "Same rights as citizens (titled land)"), ("Exception", "Maritime zone concessions"), ("Transfer tax", "1.5%"), ("Total closing costs", "Often about 3.5–4%")],
"""
<h2 id="process">The process</h2>
<ol>
<li>Choose an independent lawyer (notary) who represents only you.</li>
<li>Sign an offer and option-to-purchase agreement; the deposit goes to a regulated escrow.</li>
<li>Your lawyer checks the title and survey plan (<em>plano catastrado</em>) at the National Registry, liens, taxes, access, zoning and water availability.</li>
<li>Close before the notary, pay transfer tax and registry fees, and register the deed.</li>
</ol>

<h2 id="costs">Costs</h2>
<ul>
<li>1.5% transfer tax plus registry stamps and notary fees; total closing costs are often about 3.5–4% of the price.</li>
<li>Annual property tax of 0.25% and, above the threshold, the luxury home tax. See <a href="/money/taxes-in-costa-rica/">taxes</a>.</li>
</ul>

<h2 id="pitfalls">Common pitfalls</h2>
<ul>
<li>Land without a water connection or permit to build.</li>
<li>Steep lots with landslide risk or difficult access in the rain.</li>
<li>Beachfront land that's actually a <a href="/moving/maritime-zone/">maritime zone concession</a>.</li>
</ul>
<p>Property worth at least US$150,000 can qualify you for <a href="/residency/inversionista/">investor residency</a>.</p>
""" + wise_box(),
[SRC_TT_PROP, SRC_RT_PROP, ("Registro Nacional de Costa Rica", "https://www.rnpdigital.com/"), SRC_TT_LUX],
["/moving/maritime-zone/", "/residency/inversionista/", "/money/taxes-in-costa-rica/"],
[("Can foreigners buy property in Costa Rica?", "Yes, with the same rights as citizens for titled property. The maritime zone along the coast has special rules."),
 ("What are closing costs in Costa Rica?", "Usually about 3.5–4% in total, including 1.5% transfer tax, registry stamps and notary fees.")]),

pg("/moving/maritime-zone/", MV, "Costa Rica's Maritime Zone: Beachfront Concessions Explained",
"Costa Rica's maritime zone and concessions", "How Costa Rica's maritime zone works: the 200-metre strip, the 50-metre public zone, concessions, the five-year residency rule for foreigners and what to check before buying beachfront.",
"Under Costa Rica's Maritime Terrestrial Zone Law (Law 6043), the first 200 metres inland from the high-tide line belong to the state. The first 50 metres are public and can't be built on; the next 150 metres can only be occupied under a concession granted by the municipality, which is a lease, not ownership. Foreigners need five years of residency to hold a concession directly.",
[("Total zone", "200 m from high tide"), ("Public zone", "First 50 m, no building"), ("Restricted zone", "Next 150 m, concessions"), ("Foreigners", "5 years' residency to hold a concession")],
"""
<h2 id="concession">What a concession is</h2>
<p>A concession is a right to use land for a set term, with annual fees to the municipality and conditions on use and building. It can be renewed, but it's not freehold title.</p>

<h2 id="foreigners">Rules for foreigners</h2>
<p>Foreigners without five years of residency, and companies majority-owned by foreigners, generally can't hold concessions. Structures that try to get around this carry risk.</p>

<h2 id="check">Before you buy near the beach</h2>
<ul>
<li>Ask your lawyer whether the land is titled or a concession.</li>
<li>Check the municipality's coastal zoning plan (<em>plan regulador costero</em>).</li>
<li>Confirm concession fees and the remaining term.</li>
</ul>
""",
[SRC_TT_PROP, SRC_RT_PROP, wiki("Costa_Rica", "Wikipedia: Costa Rica")],
["/moving/buying-property/", "/where-to-live/guanacaste/", "/residency/permanent-residency-and-citizenship/"],
[("Can foreigners own beachfront property in Costa Rica?", "Titled land beyond the 200-metre maritime zone, yes. Within the zone, use is through concessions, which foreigners can hold only after five years' residency."),
 ("What is the 50-metre public zone?", "The first 50 metres from the high-tide line, which is public and can't be built on or occupied.")]),

pg("/moving/phones-and-internet/", MV, "Phones, Internet and Utilities in Costa Rica for Expats",
"Phones, internet and utilities", "Setting up phones, internet and utilities in Costa Rica: Kölbi, Claro and Liberty, fibre and Starlink, electricity from ICE or local co-ops, water and mail.",
"Costa Rica's state utility ICE runs the Kölbi mobile network and much of the electricity grid, with private competitors such as Claro and Liberty in telecoms and local cooperatives supplying power in some regions. Fibre internet is available in most towns, and satellite internet covers rural areas. Utilities are usually paid online or through SINPE.",
[("Mobile", "Kölbi, Claro, Liberty"), ("Internet", "Fibre in towns; satellite in rural areas"), ("Electricity", "ICE, CNFL or regional co-ops"), ("Water", "AyA or local ASADA")],
"""
<h2 id="phones">Phones</h2>
<p>Prepaid and postpaid plans are available; postpaid usually needs residency or a local account. Kölbi tends to have the widest rural coverage. WhatsApp is the main way people communicate.</p>

<h2 id="internet">Internet</h2>
<p>Check availability at the exact address before renting or buying. Remote workers often keep a backup, such as mobile data or a second provider.</p>

<h2 id="utilities">Electricity and water</h2>
<p>Electricity costs more than many expats expect, especially with air conditioning. Water comes from the national water utility (AyA) or a local community association (ASADA). Outages happen in storms; a UPS for electronics is worth having.</p>
""" + mail_box(),
[("Kölbi (ICE)", "https://www.kolbi.cr/"), ("Instituto Costarricense de Electricidad (ICE)", "https://www.grupoice.com/"), SRC_ICT],
["/getting-started/first-30-days/", "/moving/renting-long-term/", "/residency/digital-nomad-visa/"],
[("Is internet good in Costa Rica?", "In most towns, fibre is available and fast enough for remote work. Rural areas may rely on satellite."),
 ("Is electricity expensive in Costa Rica?", "It's higher than many expats expect, especially with air conditioning on the coast.")]),
]
