"""Scene descriptions in Hindi and Marathi."""
from collections import Counter

# English name: (Hindi, Marathi)
NAMES = {
    "person": ("व्यक्ति", "व्यक्ती"), "bottle": ("बोतल", "बाटली"),
    "cup": ("कप", "कप"), "chair": ("कुर्सी", "खुर्ची"),
    "book": ("किताब", "पुस्तक"), "cell phone": ("मोबाइल फ़ोन", "मोबाईल फोन"),
    "laptop": ("लैपटॉप", "लॅपटॉप"), "remote": ("रिमोट", "रिमोट"),
    "backpack": ("बैग", "बॅग"), "handbag": ("हैंडबैग", "हँडबॅग"),
    "keyboard": ("कीबोर्ड", "कीबोर्ड"), "mouse": ("माउस", "माउस"),
    "tv": ("टीवी", "टीव्ही"), "dining table": ("मेज़", "टेबल"),
    "bed": ("बिस्तर", "पलंग"), "couch": ("सोफ़ा", "सोफा"),
    "clock": ("घड़ी", "घड्याळ"), "spoon": ("चम्मच", "चमचा"),
    "car": ("कार", "कार"), "dog": ("कुत्ता", "कुत्रा"), "cat": ("बिल्ली", "मांजर"),
}
PLACES = {
    "on the left": ("बाईं ओर", "डावीकडे"),
    "in the centre": ("बीच में", "मध्यभागी"),
    "on the right": ("दाईं ओर", "उजवीकडे"),
}


def describe(detections, lang):
    """lang is 'hi' (Hindi) or 'mr' (Marathi)."""
    i = 0 if lang == "hi" else 1
    if not detections:
        return ("मुझे कोई वस्तु पहचान में नहीं आ रही है।",
                "मला कोणतीही वस्तू ओळखता येत नाही.")[i]
    counts = Counter((d["name"], d["position"]) for d in detections)
    other = ("अन्य वस्तु", "इतर वस्तू")[i]
    parts = [f"{PLACES[place][i]} {n} {NAMES[name][i] if name in NAMES else other}"
             for (name, place), n in counts.items()]
    return ", ".join(parts) + (" है।", " आहे.")[i]