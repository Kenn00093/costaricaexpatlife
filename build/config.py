"""Site-wide settings for CostaRicaExpatLife.com."""

SITE_NAME = "Costa Rica Expat Life"
SITE_URL = "https://costaricaexpatlife.com"
SITE_TAGLINE = "Practical, up-to-date guidance for moving to and living in Costa Rica"
LANG = "en-CA"

# While False, every page is noindex. Flip to True once Ken approves the design.
SITE_LIVE = False

# Kit (kit.com) form ID for the free checklist sign-up. Empty = page shows "sign-up opens soon".
KIT_FORM_ID = ""

# Paid guide. Until it launches, GUIDE_BUY_URL stays empty and promos point to the guide page.
GUIDE_PATH = "/relocation-guide/"
GUIDE_NAME = "The Costa Rica Relocation Guide"
GUIDE_BUY_URL = ""
GUIDE_PRICE = "US$49"
LAST_CHECKED_HUMAN = "December 2026"

NAV = [
    ("/getting-started/", "Start here"),
    ("/residency/", "Residency"),
    ("/money/", "Money"),
    ("/healthcare/", "Healthcare"),
    ("/where-to-live/", "Where to live"),
    ("/moving/", "Moving and housing"),
]

SECTIONS = {
    "getting-started": ("Start here", "/getting-started/"),
    "residency": ("Residency", "/residency/"),
    "money": ("Money", "/money/"),
    "healthcare": ("Healthcare", "/healthcare/"),
    "where-to-live": ("Where to live", "/where-to-live/"),
    "moving": ("Moving and housing", "/moving/"),
}
