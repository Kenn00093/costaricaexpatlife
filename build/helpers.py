"""Shared link helpers and sources for Costa Rica Expat Life content files."""
AFF = 'rel="sponsored nofollow noopener" target="_blank"'
CHECKED = "2026-12-11"

WISE = "https://wise.prf.hn/click/camref:1011l6uLWU"
INTL_INS = "https://www.internationalinsurance.com/quote/global-health-plans/?utm_medium=cpl&amp;utm_source=costaricaexpatlife&amp;a_bid=dedbdc12"
SAFETYWING = "https://safetywing.com/nomad-insurance?referenceID=26645558&amp;utm_source=26645558&amp;utm_medium=Ambassador&amp;utm_campaign=costaricaexpatlife"
GENKI = "https://genki.world/products/native?with=panamaexpatlife"
PREPLY = "https://preply.sjv.io/c/8337838/1987575/24422"
ITALKI = "https://www.italki.com/affshare?ref=af34599678"
ROCKET = "https://www.jdoqocy.com/click-101955739-12142566"  # Rocket Spanish (CJ, approved 15 Dec 2026)
MAILBOX = "https://travelingmailbox.com/?ref=3957"


def wise_box():
    return (f'<p class="book">To move money from Canada, the US or Europe, compare your bank\'s rate and fees with <a href="{WISE}" {{AFF}}>Wise</a>, '
            'which shows the exchange rate and total fee before you send.</p>')


def health_box():
    return (f'<p class="book">For private international health cover, get a comparison quote from <a href="{INTL_INS}" {{AFF}}>International Insurance</a>. '
            f'Remote workers can also look at <a href="{GENKI}" {{AFF}}>Genki</a> or <a href="{SAFETYWING}" {{AFF}}>SafetyWing</a>. Read the exclusions for pre-existing conditions carefully.</p>')


def spanish_box():
    return (f'<p class="book">Start Spanish before you move: online tutors on <a href="{ITALKI}" {{AFF}}>italki</a> or '
            f'<a href="{PREPLY}" {{AFF}}>Preply</a> let you practise an hour at a time from home. '
            f'To study on your own, <a href="{ROCKET}" {{AFF}}>Rocket Spanish</a> is a self-paced Latin American Spanish course you pay for once.</p>')


def mail_box():
    return (f'<p class="book">Costa Rica has no reliable home mail delivery in many areas. A virtual mailbox such as '
            f'<a href="{MAILBOX}" {{AFF}}>Traveling Mailbox</a> gives you a US address and scans your letters.</p>')


SRC_RT_RES = ("Rio Times: Costa Rica residency 2026, income tests from US$1,000", "https://www.riotimesonline.com/costa-rica-visa-residency/")
SRC_RT_RES2 = ("Rio Times: How to get residency in Costa Rica in 2026", "https://www.riotimesonline.com/residency-costa-rica-foreigners-2026/")
SRC_RT_PR = ("Rio Times: Permanent residency and citizenship (2026)", "https://www.riotimesonline.com/costa-rica-permanent-residency-citizenship-2026/")
SRC_RT_NOMAD = ("Rio Times: Costa Rica digital nomad visa 2026", "https://www.riotimesonline.com/costa-rica-digital-nomad-visa-2026/")
SRC_RT_HEALTH = ("Rio Times: Costa Rica healthcare for expats, Caja and private (2026)", "https://www.riotimesonline.com/healthcare-costa-rica-expats/")
SRC_RT_TAX = ("Rio Times: Taxes in Costa Rica for expats (2026)", "https://www.riotimesonline.com/taxes-costa-rica-expats-2026/")
SRC_RT_PROP = ("Rio Times: Costa Rica property guide for foreigners (2026)", "https://www.riotimesonline.com/buying-property-costa-rica-foreigners-2026/")
SRC_RT_PETS = ("Rio Times: Bringing your pet to Costa Rica, SENASA rules (2026)", "https://www.riotimesonline.com/bringing-your-pet-to-costa-rica-senasa-rules-2026/")
SRC_RT_LATAM = ("Rio Times: Best Latin American countries for expats (2026)", "https://www.riotimesonline.com/best-latin-american-countries-expats-2026/")
SRC_DGME = ("Dirección General de Migración y Extranjería (DGME)", "https://www.migracion.go.cr/")
SRC_CCSS = ("Caja Costarricense de Seguro Social (CCSS)", "https://www.ccss.sa.cr/")
SRC_BCCR = ("Banco Central de Costa Rica: Exchange rates", "https://www.bccr.fi.cr/")
SRC_FX = ("Tico Times: Dollar falls to lowest level since 2004 (Dec 2026)", "https://ticotimes.net/2026/12/05/costa-rica-dollar-official-exchange-rate-lowest-since-2004")
SRC_TT_PROP = ("Tico Times: Buying property in Costa Rica, what foreign buyers need to know (Sept 2026)", "https://ticotimes.net/2026/09/11/buying-property-in-costa-rica-what-foreign-buyers-need-to-know")
SRC_TT_LUX = ("Tico Times: Luxury home tax due 15 January (Dec 2026)", "https://ticotimes.net/2026/12/04/costa-rica-luxury-home-tax-2027-deadline")
SRC_TT_DRIVE = ("Tico Times: Driving licence rules for tourists and expats (Aug 2026)", "https://ticotimes.net/2026/08/30/costa-rica-eases-driving-license-rules-for-tourists-and-expats")
SRC_TT_CAR = ("Tico Times: Before you buy a new car in Costa Rica (May 2026)", "https://ticotimes.net/2026/05/14/before-you-buy-that-new-car-in-costa-rica-read-this")
SRC_TT_CARIMP = ("Tico Times: Used-car imports fall after tax change (Oct 2026)", "https://ticotimes.net/2026/10/23/costa-rica-used-car-imports-drop-tax-loophole")
SRC_SENASA = ("SENASA: National Animal Health Service", "https://www.senasa.go.cr/")
SRC_USDA_PET = ("USDA APHIS: Pet travel from the US to Costa Rica", "https://www.aphis.usda.gov/pet-travel/us-to-another-country-export/pet-travel-us-costa-rica")
SRC_GC = ("Government of Canada: Costa Rica travel advice", "https://travel.gc.ca/destinations/costa-rica")
SRC_US = ("US State Department: Costa Rica country information", "https://travel.state.gov/content/travel/en/international-travel/International-Travel-Country-Information-Pages/CostaRica.html")
SRC_HACIENDA = ("Ministerio de Hacienda (tax authority)", "https://www.hacienda.go.cr/")
SRC_IRS = ("IRS: US citizens and residents abroad", "https://www.irs.gov/individuals/international-taxpayers/us-citizens-and-resident-aliens-abroad")
SRC_CRA = ("Canada Revenue Agency: Determining your residency status", "https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/individuals-leaving-entering-canada-non-residents/determining-your-residency-status.html")
SRC_ICT = ("Visit Costa Rica: Official tourism board site", "https://www.visitcostarica.com/en")


def wiki(title, label=None):
    return (label or f"Wikipedia: {title.replace('_', ' ')}", f"https://en.wikipedia.org/wiki/{title}")
