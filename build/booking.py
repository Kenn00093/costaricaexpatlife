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
