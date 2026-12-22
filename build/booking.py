"""Booking.com links through CJ Affiliate (approved 10 Dec 2026, advertiser Booking.com LATAM 7864342).

Deep links: https://www.kqzyfj.com/click-<site PID>-<link AID>?url=<Booking.com page>.
tracking.py adds sid=<site code>-<page> to every CJ link at build time.
"""
import urllib.parse as _up

CJ_PID = "101955739"      # this site's CJ promotional property ID
CJ_AID = "17293137"     # Booking.com LATAM evergreen deep link
_AFF = 'rel="sponsored nofollow noopener" target="_blank"'


def booking_url(place=None):
    """Booking.com search results for a place (or the home page)."""
    dest = "https://www.booking.com/"
    if place:
        dest = "https://www.booking.com/searchresults.html?ss=" + _up.quote_plus(place)
    return f"https://www.kqzyfj.com/click-{CJ_PID}-{CJ_AID}?url=" + _up.quote(dest, safe="")


def booking_link(place, text):
    return f'<a href="{booking_url(place)}" {_AFF}>{text}</a>'


def _box(place, what):
    return (f'<p class="book">Visiting first? Compare {what} on {booking_link(place, "Booking.com")}, '
            'with recent guest reviews and the cancellation terms shown before you book.</p>')


# Booking.com boxes appended to page bodies at build time (build.py).
STAY = {path: _box(place, what) for path, place, what in [
    ('/getting-started/scouting-trip/', 'Costa Rica', 'places to stay in each area on your shortlist (filter for apartments and houses with a kitchen)'),
    ('/getting-started/start-here/', 'Costa Rica', 'places to stay for your scouting trip'),
    ('/getting-started/first-30-days/', 'San José, Costa Rica', 'places to stay for your first nights in San José'),
    ('/moving/renting-long-term/', 'Costa Rica', 'short stays to use as a base while you look for a long-term rental'),
    ('/where-to-live/', 'Costa Rica', 'places to stay in the areas on your shortlist'),
    ('/where-to-live/compared/', 'Costa Rica', 'places to stay in the areas on your shortlist'),
    ('/where-to-live/atenas-and-grecia/', 'Atenas, Costa Rica', 'places to stay in and around Atenas'),
    ('/where-to-live/caribbean-coast/', 'Puerto Viejo de Talamanca, Costa Rica', 'places to stay around Puerto Viejo'),
    ('/where-to-live/costa-ballena/', 'Uvita, Costa Rica', 'places to stay in Uvita and nearby'),
    ('/where-to-live/escazu-and-santa-ana/', 'Escazú, Costa Rica', 'places to stay in Escazú'),
    ('/where-to-live/guanacaste/', 'Tamarindo, Costa Rica', 'places to stay in Tamarindo and nearby beach towns'),
    ('/where-to-live/lake-arenal-and-san-ramon/', 'Nuevo Arenal, Costa Rica', 'places to stay around Lake Arenal'),
    ('/where-to-live/nosara-and-samara/', 'Nosara, Costa Rica', 'places to stay in Nosara'),
]}
