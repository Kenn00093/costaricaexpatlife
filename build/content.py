"""All pages for Costa Rica Expat Life. build.py imports PAGES, CHECKLIST and GUIDE_HOOKS from here."""
from helpers import AFF, ITALKI, PREPLY, ROCKET, MAILBOX, WISE
from content1 import PAGES1
from content2 import PAGES2
from content3 import PAGES3

PAGES = PAGES1 + PAGES2 + PAGES3

GUIDE_HOOKS = {
    "/": "Ready to plan the move properly? The guide puts every step, cost and form in order, from twelve months out to your first year.",
    "/getting-started/start-here/": "Want the whole plan in one place? The guide turns this roadmap into a month-by-month plan, with budgets and checklists for every step.",
    "/residency/residency-options/": "The guide walks through each residency route step by step, with the document trail, timelines, renewals and how to keep your status.",
    "/residency/residency-documents/": "The guide has a document checklist for each route, with the order to request them so nothing expires before you file.",
    "/money/cost-of-living/": "The guide has monthly budgets for Central Valley, beach and rural living, plus a one-time budget for the move itself.",
    "/healthcare/the-caja/": "The guide explains Caja registration step by step, how contributions are set, and how to combine it with private cover.",
    "/moving/buying-property/": "The guide's buying section covers due diligence, escrow, closing costs, taxes and the maritime zone, step by step.",
    "/where-to-live/compared/": "The guide compares every region on climate, healthcare, costs and community, with a scouting plan for each.",
}

CHECKLIST = [
("12 months before", [
  "Make a scouting trip of two to three weeks, ideally in the rainy season.",
  "Shortlist one or two regions.",
  f'Start Spanish lessons, even an hour a week, for example with an online tutor on <a href="{ITALKI}" {AFF}>italki</a> or <a href="{PREPLY}" {AFF}>Preply</a>, or a self-study course such as <a href="{ROCKET}" {AFF}>Rocket Spanish</a>.',
  "Work out which residency route you qualify for: pensionado, rentista or inversionista.",
]),
("9 months before", [
  "Choose an independent Costa Rican immigration lawyer.",
  "Get your lawyer's document list for your route.",
  "Order birth and marriage certificates and pension or income letters.",
  "Talk to a cross-border tax adviser about leaving Canada or the US.",
]),
("6 months before", [
  "Order police record checks last, so they're still valid when you file.",
  "Have documents apostilled in the issuing country.",
  "Compare private health insurance, and plan for the Caja.",
  "Start your pets' vaccination and parasite-treatment timeline with your vet.",
  "Decide what to ship, store, sell or give away.",
]),
("3 months before", [
  "Book a furnished short-term rental for arrival.",
  "Get moving quotes that include all customs duties.",
  f'Compare transfer services for moving money, such as <a href="{WISE}" {AFF}>Wise</a>.',
  "Book flights, including pet travel.",
]),
("1 month before", [
  "Collect original documents for your lawyer.",
  "Book the vet exam within 14 days of departure and parasite treatment within 15 days, then get the health certificate endorsed.",
  f'Set up mail handling. A virtual mailbox such as <a href="{MAILBOX}" {AFF}>Traveling Mailbox</a> scans your letters.',
  "Keep bank accounts and a credit card open at home.",
]),
("First weeks in Costa Rica", [
  "Get official Spanish translations and file your residency application with your lawyer.",
  "Get a local SIM and phone number.",
  "Start opening a bank account; set up SINPE Móvil once it's open.",
  "Register with the Caja once residency is approved.",
  "Join local community groups.",
]),
]

from mail_vpn import add_mail_vpn  # noqa: E402
PAGES = add_mail_vpn(PAGES)

from linker import link_page  # noqa: E402
for _p in PAGES:
    _p["body"], _n = link_page(_p["path"], _p["body"])
    _p["body"] = _p["body"].replace("{AFF}", AFF)
