"""Mail and VPN guides (Traveling Mailbox and NordVPN), added 2026-12-21.

PAGES_MV holds the two pages. INBOUND adds one line to existing guides so they link here.
NordVPN runs on CJ: tracking.py adds sid=<site>-<page>. Traveling Mailbox has one code for all sites.
"""

PAGES_MV = [
{
"path": '/moving/getting-your-mail/',
"title": 'Getting Your Mail in Costa Rica: PO Boxes, Parcels and Virtual Mailboxes | Costa Rica Expat Life',
"h1": 'Getting your mail in Costa Rica',
"kicker": 'Moving and housing',
"description": 'How expats get mail in Costa Rica: a post office box for local letters, parcel services for shopping, and a virtual mailbox for bank and tax letters from home.',
"lead": 'Most expats use two systems: a post office box (apartado) or a local parcel service for things sent to Costa Rica, and a virtual mailbox for bank, pension and tax letters from home. Set up the mailbox before you move.',
"checked": '2026-12-21',
"facts": [
    ('Local letters', 'Post office box (apartado)'),
    ('Online shopping', 'Parcel service'),
    ('Letters from home', 'Virtual mailbox'),
    ('Set up', 'Before you move'),
],
"body": """
<h2 id="local">Mail sent to Costa Rica</h2>
<p>Many homes have no street number, and addresses are often directions from a landmark. Correos de Costa Rica delivers in some areas, so ask your local branch what it covers.</p>
<ul>
<li><strong>Post office box (<em>apartado</em>):</strong> the most reliable option for letters. Reported costs are under US$100 a year, and you can usually open one with your passport.</li>
<li><strong>Parcel services:</strong> several companies give you a Miami address for online shopping, then bring the parcel to Costa Rica. Duty and freight are extra.</li>
<li><strong>International couriers:</strong> best for a passport or bank card.</li>
</ul>
<h2 id="virtual-mailbox">Letters from the US: use a virtual mailbox</h2>
<p><a href="https://travelingmailbox.com/?ref=3957" rel="sponsored nofollow noopener" target="_blank">Traveling Mailbox</a> gives you a US street address. Your letters go there instead of to your old home, and you read them online from Costa Rica. You can have mail opened and scanned, forwarded anywhere in the world, or shredded.</p>
<ul>
<li><strong>Price:</strong> US$15 a month for up to 40 envelopes and 35 scanned pages, or US$25 for 100 envelopes and 80 pages. Junk mail doesn't count.</li>
<li><strong>Forwarding:</strong> postage plus US$2 a shipment, by USPS, UPS or FedEx.</li>
<li><strong>Cheques:</strong> they can be posted to your bank for deposit for US$4.95 each, plus postage.</li>
</ul>
<h3>Setting it up</h3>
<ol>
<li>Sign up at <a href="https://travelingmailbox.com/?ref=3957" rel="sponsored nofollow noopener" target="_blank">Traveling Mailbox</a> and choose your address.</li>
<li>Fill in USPS Form 1583, which lets the company receive your mail. You need two forms of ID.</li>
<li>Confirm your identity on a video call. You can do this from abroad, but it's easier before you leave.</li>
<li>File a change of address with USPS, then update your bank, card companies and tax office.</li>
</ol>
<p>Ask your bank first whether it accepts a mailbox service as your address. Some want a home address on file as well.</p>
<h2 id="not-american">If your mail isn't from the US</h2>
<p>The address is in the US, so it only helps with mail sent there. For Canada, the UK, Australia and elsewhere, use your own post office's redirection service or a trusted relative, and switch every account you can to paperless.</p>
<h2 id="checklist">Before you move</h2>
<ul>
<li>List everyone who still posts you letters: banks, pensions, the tax office, insurers.</li>
<li>Switch what you can to paperless, then move the rest to your new address.</li>
<li>Keep a card and a bank account open at home. See <a href="/money/banking/">banking in Costa Rica</a>.</li>
<li>Allow for tax forms. See <a href="/money/taxes-at-home/">taxes at home</a>.</li>
</ul>
""",
"faq": [
    ('Is there home mail delivery in Costa Rica?', "In some areas. Many expats rent a post office box because it's more reliable."),
    ('How do expats get US mail in Costa Rica?', 'Many use a virtual mailbox: letters go to a US address, and you read the scans online.'),
    ('How much does Traveling Mailbox cost?', 'Plans start at US$15 a month for up to 40 envelopes and 35 scanned pages.'),
],
"sources": [
    ('CRIE: sending and receiving mail in Costa Rica', 'https://crie.cr/navigating-costa-ricas-postal-system-a-users-guide/'),
    ('Two Weeks in Costa Rica: getting mail and packages', 'https://www.twoweeksincostarica.com/getting-mail-packages-costa-rica/'),
    ('USPS: Form 1583, delivery of mail through an agent (PDF)', 'https://about.usps.com/forms/ps1583.pdf'),
],
"related": ['/moving/phones-and-internet/', '/moving/vpn/', '/money/banking/'],
},
{
"path": '/moving/vpn/',
"title": 'Why Expats in Costa Rica Use a VPN: Banking, Streaming and Privacy | Costa Rica Expat Life',
"h1": 'Using a VPN in Costa Rica',
"kicker": 'Moving and housing',
"description": 'Why a VPN matters when you live in Costa Rica: home bank logins, government sites, streaming and shared Wi-Fi, plus how to set up NordVPN.',
"lead": 'When you live abroad, a VPN becomes part of managing life at home: some banks, pension and government sites block or flag logins from Costa Rica. A VPN lets you connect through your home country. We suggest NordVPN.',
"checked": '2026-12-21',
"facts": [
    ('Legal in Costa Rica', 'Yes'),
    ('Most useful for', 'Banks and official sites'),
    ('Our pick', 'NordVPN'),
    ('Set up', 'Before you move'),
],
"body": """
<h2 id="why">Why it matters when you live abroad</h2>
<ul>
<li><strong>Banks and pensions:</strong> a blocked login can lock you out of your money until you phone home.</li>
<li><strong>Government and tax sites:</strong> some are unreliable or closed to foreign connections.</li>
<li><strong>Streaming:</strong> your subscriptions may show a different catalogue.</li>
<li><strong>Privacy:</strong> useful in cafés and shared offices, and with your internet provider at home.</li>
</ul>
<p>A VPN hides where you're connecting from, but it doesn't change your obligations. Tell your bank you've moved if its terms require it.</p>
<h2 id="what">What a VPN does, and what it doesn't</h2>
<p>A VPN encrypts your connection and sends it through a server in a country you choose. The Wi-Fi owner can't see which sites you visit, and websites see the server's location instead of yours.</p>
<p>It isn't a cure-all. The US Federal Trade Commission says public Wi-Fi is now usually safe, because most websites encrypt your data. A VPN adds privacy on top of that, but it won't protect you from a scam site or a weak password.</p>
<h2 id="nordvpn">Why we suggest NordVPN</h2>
<p><a href="https://www.jdoqocy.com/click-101955739-15545954" rel="sponsored nofollow noopener" target="_blank">NordVPN</a> is a well-known paid service that suits travel:</p>
<ul>
<li>One account covers up to 10 devices, so a family can share it.</li>
<li>It has servers in most countries, including the US, Canada and the UK, as well as Costa Rica.</li>
<li>There are apps for phones, computers and many TVs.</li>
<li>It has a 30-day money-back guarantee, so you can test it before you travel.</li>
</ul>
<p class="book"><a href="https://www.jdoqocy.com/click-101955739-15545954" rel="sponsored nofollow noopener" target="_blank">See NordVPN plans</a></p>
<h2 id="setup">Set it up before you leave</h2>
<ol>
<li>Install <a href="https://www.jdoqocy.com/click-101955739-15545954" rel="sponsored nofollow noopener" target="_blank">NordVPN</a> on every device while you're still at home.</li>
<li>Connect to a server in your home country and test your bank, email and streaming apps.</li>
<li>Turn on automatic connection for unknown Wi-Fi networks.</li>
<li>Check how your bank sends login codes. If it uses text messages, keep your home number working.</li>
</ol>
<p>If a site refuses to load with the VPN on, try another server or turn it off for that site. Check each streaming service's terms too, because some limit use outside your home country.</p>
<p>You'll need a decent home connection first: see <a href="/moving/phones-and-internet/">phones and internet</a>.</p>
""",
"faq": [
    ('Is it legal to use a VPN in Costa Rica?', 'Yes. VPNs are legal in Costa Rica. Anything that is illegal without one is still illegal with one.'),
    ('Do I need a VPN in Costa Rica?', "It isn't essential, but it's useful if you use hotel or café Wi-Fi a lot, log in to a home bank account, or want extra privacy."),
    ('Are free VPNs good enough?', 'Usually not for regular use. Many are slow or limit your data, and some make money from your browsing data. A paid service with a refund period is a safer choice.'),
],
"sources": [
    ('US Federal Trade Commission: are public Wi-Fi networks safe?', 'https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know'),
    ('NordVPN: features and guarantee', 'https://nordvpn.com/pro/'),
    ('Comparitech: where VPNs are legal', 'https://www.comparitech.com/vpn/where-are-vpns-legal-banned/'),
],
"related": ['/moving/phones-and-internet/', '/moving/getting-your-mail/', '/money/banking/'],
},
]

INBOUND = {
    '/moving/phones-and-internet/': '<p>Once you\'re connected, see <a href="/moving/vpn/">using a VPN in Costa Rica</a> and <a href="/moving/getting-your-mail/">getting your mail</a>.</p>',
}


def add_mail_vpn(pages):
    have = {p['path'] for p in pages}
    assert set(INBOUND) <= have, set(INBOUND) - have
    for p in pages:
        p['body'] += INBOUND.get(p['path'], '')
    return pages + PAGES_MV
