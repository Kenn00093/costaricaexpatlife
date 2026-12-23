"""Short <title> tags (about 60 characters) so Google does not cut them off. Page headings are unchanged."""
import html

from config import SITE_NAME

SHORT_TITLES = {
    '/': 'Costa Rica Expat Life: Moving to Costa Rica, Explained',
    '/getting-started/costa-rica-vs-panama/': 'Costa Rica vs Panama for Expats: Residency and Costs',
    '/getting-started/is-costa-rica-safe/': 'Is Costa Rica Safe to Live In? Crime and Natural Hazards',
    '/healthcare/hospitals/': 'Hospitals in Costa Rica for Expats: Private and Public',
    '/healthcare/': 'Healthcare in Costa Rica for Expats: Caja and Insurance',
    '/healthcare/the-caja/': "The Caja (CCSS) for Expats: Costa Rica's Public Healthcare",
    '/money/banking/': 'Banking in Costa Rica for Expats: Accounts and SINPE Móvil',
    '/money/cost-of-living/': 'Cost of Living in Costa Rica 2026: Real Monthly Budgets',
    '/money/': 'Money in Costa Rica for Expats: Costs, Banks and Taxes',
    '/money/moving-money/': 'Moving Money to Costa Rica: Transfers and Exchange Rates',
    '/money/retiring-on-a-pension/': 'Retiring in Costa Rica on a Pension: Budget and Residency',
    '/money/taxes-at-home/': 'Moving to Costa Rica: Taxes for Canadians and Americans',
    '/money/taxes-in-costa-rica/': 'Taxes in Costa Rica for Expats: Income, Property and More',
    '/moving/buying-property/': 'Buying Property in Costa Rica as a Foreigner: Costs, Steps',
    '/moving/getting-your-mail/': 'Getting Your Mail in Costa Rica: PO Boxes and Mailboxes',
    '/moving/renting-long-term/': 'Renting Long Term in Costa Rica: Leases and Deposits',
    '/moving/shipping-belongings/': 'Shipping Belongings to Costa Rica: Containers and Customs',
    '/moving/vpn/': 'Why Expats in Costa Rica Use a VPN: Banking and Streaming',
    '/relocation-guide/': 'The Costa Rica Relocation Guide: Moving Step by Step',
    '/residency/': 'Costa Rica Residency: Pensionado, Rentista and Investor',
    '/residency/inversionista/': 'Costa Rica Investor Residency 2026: US$150,000 Rules',
    '/residency/pensionado/': 'Costa Rica Pensionado Residency 2026: Requirements',
    '/residency/rentista/': 'Costa Rica Rentista Residency 2026: Income or Deposit',
    '/residency/residency-documents/': 'Costa Rica Residency Documents: Apostilles, Translations',
    '/residency/residency-options/': 'Costa Rica Residency Options in 2026 Compared',
    '/where-to-live/caribbean-coast/': "Living on Costa Rica's Caribbean Coast: Puerto Viejo",
}


def short_title(path, title):
    """Title tag text: a short version where one is set, and the site name only when it fits (Google shows it anyway)."""
    title = SHORT_TITLES.get(path, title)
    full = title if SITE_NAME in title else f"{title} | {SITE_NAME}"
    return full if len(html.unescape(full)) <= 62 else title.replace(f" | {SITE_NAME}", "")
