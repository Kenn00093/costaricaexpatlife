"""Contextual internal linking: link the first natural mention of a key place or topic in each guide.

Rules: only in body text (<p>/<li>), never inside an existing link, heading or affiliate box;
each target at most once per page; skip targets the page already links to; skip self-links;
at most MAX_NEW new links per page.
"""
import re

MAX_NEW = 6

# (regex, target). First match wins; order = priority.
TERMS = [
    (r"pensionados?", "/residency/pensionado/"),
    (r"rentistas?", "/residency/rentista/"),
    (r"inversionista|investor residency", "/residency/inversionista/"),
    (r"digital nomad (?:stay|visa)", "/residency/digital-nomad-visa/"),
    (r"apostill(?:e|ed|es)|police (?:record )?checks?", "/residency/residency-documents/"),
    (r"DIMEX", "/residency/dimex-card-and-renewals/"),
    (r"permanent residency", "/residency/permanent-residency-and-citizenship/"),
    (r"COSEVI", "/residency/drivers-licence/"),
    (r"the Caja", "/healthcare/the-caja/"),
    (r"private (?:health )?insurance", "/healthcare/private-health-insurance/"),
    (r"private hospitals?|Hospital CIMA", "/healthcare/hospitals/"),
    (r"SINPE Móvil", "/money/banking/"),
    (r"territorial", "/money/taxes-in-costa-rica/"),
    (r"FBAR|departure tax", "/money/taxes-at-home/"),
    (r"colón", "/money/cost-of-living/"),
    (r"Escazú", "/where-to-live/escazu-and-santa-ana/"),
    (r"Atenas|Grecia", "/where-to-live/atenas-and-grecia/"),
    (r"Guanacaste", "/where-to-live/guanacaste/"),
    (r"Nosara|Sámara", "/where-to-live/nosara-and-samara/"),
    (r"Uvita|Dominical|Ojochal|Costa Ballena", "/where-to-live/costa-ballena/"),
    (r"Puerto Viejo|Cahuita", "/where-to-live/caribbean-coast/"),
    (r"San Ramón|Lake Arenal", "/where-to-live/lake-arenal-and-san-ramon/"),
    (r"maritime zone", "/moving/maritime-zone/"),
    (r"Law 9996", "/moving/shipping-belongings/"),
    (r"import tax(?:es)?", "/moving/bringing-a-car/"),
    (r"SENASA|pets?", "/moving/pets/"),
    (r"Kölbi|fibre", "/moving/phones-and-internet/"),
    (r"scouting trip", "/getting-started/scouting-trip/"),
    (r"Panama", "/getting-started/costa-rica-vs-panama/"),
    (r"Mexico", "/getting-started/costa-rica-vs-mexico/"),
]
TERMS = [(re.compile(r"\b(?:" + p + r")\b"), t) for p, t in TERMS]

TOKEN = re.compile(r"(<[^>]+>)")


def link_page(path, body):
    existing = set(re.findall(r'href="(/[^"#?]*)"', body))
    used = set(existing) | {path}
    parts = TOKEN.split(body)
    stack = []          # open tags we care about
    added = 0
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"<(/?)([a-z0-9]+)([^>]*)>", part)
            if not m:
                continue
            closing, tag, attrs = m.group(1), m.group(2), m.group(3)
            if tag in ("a", "h2", "h3", "p", "li", "strong", "em"):
                if closing:
                    # pop to the matching tag
                    for j in range(len(stack) - 1, -1, -1):
                        if stack[j][0] == tag:
                            del stack[j:]
                            break
                else:
                    stack.append((tag, 'class="book"' in attrs))
            continue
        if added >= MAX_NEW or not part.strip():
            continue
        tags = [t for t, _ in stack]
        if "a" in tags or "h2" in tags or "h3" in tags or any(b for _, b in stack):
            continue
        if not ("p" in tags or "li" in tags):
            continue
        text = part
        for rx, target in TERMS:
            if added >= MAX_NEW:
                break
            if target in used:
                continue
            mm = rx.search(text)
            if not mm:
                continue
            text = text[:mm.start()] + f'<a href="{target}">{mm.group(0)}</a>' + text[mm.end():]
            used.add(target)
            added += 1
            # only one new link per text node to keep prose readable
            break
        parts[i] = text
    return "".join(parts), added
