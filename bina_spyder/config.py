"""Crawler configuration for bina.az.

Central configuration for URLs, cities, property types,
and request settings.
"""

BASE_URL = "https://bina.az"

PROPERTY_TYPES = ["alqi-satqi", "kiraye"]

PROPERTY_CATEGORIES = [
    "menziller",
    "yeni-tikili",
    "kohne-tikili",
    "evler",
    "baglar",
    "ofisler",
    "qarajlar",
    "torpaq",
    "obyektler",
]

CITIES = [
    "",
    "agcabedi", "agdam", "agdas", "agstafa", "agsu", "astara", "baki",
    "balaken", "beyleqan", "berde", "bilesuvar", "celilabad", "dashkesan",
    "fizuli", "gedebey", "gence", "goranboy", "goycay", "goygol",
    "haciqabul", "xacmaz", "xankendi", "xirdalan", "xizi", "xudat",
    "imisli", "ismayilli", "kurdemir", "qax", "qazax", "qebele",
    "quba", "qusar", "lenkeran", "masalli", "mingecevir", "naftalan",
    "naxcivan", "neftcala", "oguz", "saatli", "sabirabad", "salyan",
    "samux", "siyezen", "sumqayit", "sabran", "samaxi", "seki",
    "semkir", "sirvan", "terter", "tovuz", "ucar", "yardimli",
    "yevlax", "zaqatala", "zerdab",
]

REQUEST_TIMEOUT = 30
REQUEST_HEADERS = {
    "authority": "bina.az",
    "accept": "text/html, */*; q=0.01",
    "accept-language": "en-US,en;q=0.9",
    "referer": "https://bina.az/",
    "user-agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
}

OUTPUT_DIR = "data"
OUTPUT_FILENAME = "properties"
