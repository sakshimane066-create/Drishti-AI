"""Translations and voice commands (English, Hindi, Marathi)."""
from collections import Counter

LANGS = {"en": 0, "hi": 1, "mr": 2}
NAMES = {  # English: (Hindi, Marathi). Add more here.
    "person": ("व्यक्ति", "व्यक्ती"), "chair": ("कुर्सी", "खुर्ची"),
    "bottle": ("बोतल", "बाटली"), "cup": ("कप", "कप"),
    "book": ("किताब", "पुस्तक"), "cell phone": ("फ़ोन", "फोन"),
    "laptop": ("लैपटॉप", "लॅपटॉप"), "backpack": ("बैग", "बॅग"),
    "dining table": ("मेज़", "टेबल"), "car": ("कार", "कार"),
    "dog": ("कुत्ता", "कुत्रा"), "cat": ("बिल्ली", "मांजर"),
    "tree": ("पेड़", "झाड"), "stairs": ("सीढ़ियाँ", "जिना"),
    "bag": ("बैग", "बॅग"), "pole": ("खंभा", "खांब"),
    "pothole": ("गड्ढा", "खड्डा"), "wall": ("दीवार", "भिंत"),
    "bus": ("बस", "बस"), "truck": ("ट्रक", "ट्रक"), "cow": ("गाय", "गाय"),
    "auto rickshaw": ("ऑटो रिक्शा", "रिक्षा"), "table": ("मेज़", "टेबल"),
    "bench": ("बेंच", "बाक"),
    "motorcycle": ("मोटरसाइकिल", "मोटारसायकल"), "bicycle": ("साइकिल", "सायकल"),
}
PLACES = {"on the left": ("on your left", "आपके बाईं ओर", "तुमच्या डावीकडे"),
          "in the centre": ("in front of you", "आपके सामने", "तुमच्या समोर"),
          "on the right": ("on your right", "आपके दाईं ओर", "तुमच्या उजवीकडे")}
TEXT = {
    "none": ("I do not recognise anything there.", "वहाँ कुछ पहचान में नहीं आया।", "तिथे काही ओळखता आले नाही."),
    "warn": ("Caution. {} {}.", "सावधान। {} {}।", "सावधान. {} {}."),
    "notext": ("I found no text.", "कोई लिखावट नहीं मिली।", "मजकूर सापडला नाही."),
    "unknown": ("Sorry, I did not understand.", "माफ़ कीजिए, समझ नहीं आया।", "माफ करा, समजले नाही."),
    "lang": ("Language is English.", "भाषा हिंदी है।", "भाषा मराठी आहे."),
}
# Words that trigger each command. The first match wins.
COMMANDS = [
    ("en", ["english", "इंग्लिश", "अंग्रेज़ी", "इंग्रजी"]),
    ("hi", ["hindi", "हिंदी", "हिन्दी"]),
    ("mr", ["marathi", "मराठी"]),
    ("stop", ["stop", "बंद", "रुको", "थांब"]),
    ("repeat", ["repeat", "दोबारा", "पुन्हा"]),
    ("read", ["read", "पढ़", "वाच"]),
    ("left", ["left", "बाईं", "बाएं", "डावी"]),
    ("right", ["right", "दाईं", "दाएं", "उजवी"]),
    ("centre", ["front", "सामने", "समोर"]),
    ("all", ["describe", "surroundings", "आसपास", "आजूबाजू"]),
]


def name_of(name, lang):
    if lang == "en":
        return name
    other = ("अन्य वस्तु", "इतर वस्तू")
    return NAMES.get(name, other)[LANGS[lang] - 1]


def say(key, lang, *values):
    return TEXT[key][LANGS[lang]].format(*values)


def describe(detections, lang):
    if not detections:
        return say("none", lang)
    counts = Counter((d["name"], d["position"]) for d in detections)
    return ". ".join(f"{PLACES[p][LANGS[lang]]}: {n} {name_of(x, lang)}"
                     for (x, p), n in counts.items()) + "."


def parse_command(heard):
    heard = heard.lower()
    for command, words in COMMANDS:
        if any(word in heard for word in words):
            return command
    return None