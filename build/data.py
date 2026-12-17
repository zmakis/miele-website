"""Shared data for the Miele site generator: towns, TV stations, services, FAQ."""
import math

TV_GUIDE = "https://www.ontvtonight.com/ca/guide/listings/StCatharinesNight.html"

# ---------------------------------------------------------------- towns
TOWNS = [
    # slug, name, lat, lon
    ("st-catharines", "St. Catharines", 43.159, -79.247),
    ("thorold", "Thorold", 43.116, -79.199),
    ("niagara-falls", "Niagara Falls", 43.090, -79.084),
    ("niagara-on-the-lake", "Niagara-on-the-Lake", 43.255, -79.071),
    ("welland", "Welland", 42.993, -79.248),
    ("port-colborne", "Port Colborne", 42.886, -79.250),
    ("fort-erie", "Fort Erie", 42.903, -78.935),
    ("grimsby", "Grimsby", 43.200, -79.561),
    ("beamsville", "Beamsville", 43.166, -79.477),
    ("jordan", "Jordan", 43.149, -79.369),
    ("jordan-station", "Jordan Station", 43.157, -79.377),
    ("wainfleet", "Wainfleet", 42.920, -79.375),
    ("port-robinson", "Port Robinson", 43.037, -79.214),
    ("fonthill", "Fonthill", 43.044, -79.284),
    ("fenwick", "Fenwick", 43.025, -79.360),
    ("pelham", "Pelham", 43.035, -79.300),
]

# ---------------------------------------------------------------- transmitters
SITES = {
    "cn":         ("CN Tower, Toronto", 43.6426, -79.3871),
    "hamilton":   ("Hamilton escarpment", 43.3033, -79.9619),
    "fonthill":   ("Fonthill", 43.040, -79.282),
    "grand":      ("Grand Island, NY", 43.030, -78.925),
    "southwales": ("South Wales, NY", 42.718, -78.563),
    "colden":     ("Colden, NY", 42.657, -78.626),
    "bennington": ("Cowlesville / Bennington, NY", 42.860, -78.430),
    "springville": ("Springville, NY", 42.568, -78.723),
}

# Sub-channel line-ups from RabbitEars.info signal scans of the Buffalo / Toronto
# market (mostly July 2026; WNYB July 2025). Check again from time to time:
# stations change their sub-channels every year or two.
#
# virtual channel, call sign, network, site, power factor (1 = full power;
# lower = weaker signal, so it behaves as if further away), sub-channels
STATIONS = [
    # Toronto (Canadian stations broadcast one channel each)
    ("5.1",  "CBLT",  "CBC Television",        "cn", 1.0,  []),
    ("9.1",  "CFTO",  "CTV",                   "cn", 0.75, []),
    ("19.1", "CICA",  "TVO",                   "cn", 1.0,  []),
    ("25.1", "CBLFT", "ICI Radio-Canada Télé", "cn", 1.0,  []),
    ("40.1", "CJMT",  "OMNI.2",                "cn", 0.7,  []),
    ("41.1", "CIII",  "Global",                "cn", 1.0,  []),
    ("47.1", "CFMT",  "OMNI.1",                "cn", 0.7,  []),
    ("57.1", "CITY",  "Citytv",                "cn", 0.85, []),
    # Hamilton
    ("11.1", "CHCH",  "CHCH",                  "hamilton", 1.0, []),
    ("14.1", "CITS",  "Yes TV",                "hamilton", 0.8, []),
    ("35.1", "CHCJ",  "CTV 2",                 "hamilton", 0.8, []),
    # Niagara
    ("42.1", "CKVP",  "CTV 2",                 "fonthill", 0.5, []),
    # Buffalo
    ("2.1",  "WGRZ",  "NBC",                   "southwales", 1.0,
        [("2.2", "Antenna TV"), ("2.3", "True Crime Network"), ("2.4", "Quest"), ("2.5", "Oxygen"), ("49.3", "Comet")]),
    ("4.1",  "WIVB",  "CBS",                   "colden", 1.0,
        [("4.2", "Cozi TV")]),
    ("23.1", "WNLO",  "The CW",                "colden", 1.0,
        [("23.2", "Rewind TV")]),
    ("7.1",  "WKBW",  "ABC",                   "colden", 1.0,
        [("7.2", "Bounce TV"), ("7.3", "Grit"), ("7.4", "ION Mystery"), ("7.5", "HSN"), ("7.6", "MovieSphere Gold"), ("49.2", "The Nest")]),
    ("17.1", "WNED",  "PBS",                   "grand", 0.85,
        [("17.2", "Create"), ("17.3", "PBS Kids")]),
    ("29.1", "WUTV",  "FOX",                   "grand", 1.0,
        [("29.2", "Roar"), ("29.3", "Charge!"), ("49.1", "MyNetworkTV")]),
    ("51.1", "WPXJ",  "ION",                   "bennington", 0.9,
        [("51.2", "Court TV"), ("51.3", "Defy TV"), ("51.4", "Laff"), ("51.5", "ION Plus"), ("51.6", "Busted"),
         ("51.7", "Game Show Central"), ("51.8", "QVC"), ("51.9", "Shop LC")]),
    ("67.1", "WBBZ",  "MeTV",                  "springville", 0.6,
        [("67.2", "Heroes & Icons"), ("67.3", "Story Television"), ("67.4", "Daystar"), ("67.5", "Dabl"),
         ("67.6", "Start TV"), ("67.7", "Catchy Comedy"), ("67.8", "Movies!")]),
    ("26.1", "WNYB",  "TCT",                   "grand", 0.45,
        [("26.2", "Sonlife"), ("26.3", "MeTV Toons"), ("26.4", "getTV"), ("26.5", "Shop LC"), ("26.6", "Buzzr"),
         ("26.7", "Infomercials"), ("26.8", "Infomercials"), ("26.9", "West")]),
]

TOTAL_CHANNELS = sum(1 + len(st[5]) for st in STATIONS)

REGION = {"cn": "Toronto", "hamilton": "Hamilton", "fonthill": "Niagara",
          "grand": "Buffalo", "southwales": "Buffalo", "colden": "Buffalo", "bennington": "Buffalo",
          "springville": "Buffalo"}


def distance_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def bearing(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    x = math.sin(dl) * math.cos(p2)
    y = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    return (math.degrees(math.atan2(x, y)) + 360) % 360


def compass(deg):
    pts = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
           "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]
    return pts[int((deg + 11.25) // 22.5) % 16]


def rating(effective_km):
    """Very rough reception class from distance adjusted for power."""
    if effective_km < 45:
        return "strong"
    if effective_km < 85:
        return "good"
    if effective_km < 125:
        return "fringe"
    return "weak"


RATING_TEXT = {
    "strong": "Strong",
    "good": "Good",
    "fringe": "Possible",
    "weak": "Unlikely",
}


def town_report(lat, lon):
    rows = []
    for vc, call, net, site, power, subs in STATIONS:
        _, slat, slon = SITES[site]
        d = distance_km(lat, lon, slat, slon)
        eff = d / (power ** 0.5)
        b = bearing(lat, lon, slat, slon)
        rows.append({
            "ch": vc, "call": call, "net": net, "region": REGION[site],
            "km": round(d), "dir": compass(b), "deg": round(b),
            "rating": rating(eff),
            "url": schedule_link(call, net, TV_GUIDE),
            "subs": [{"ch": c, "net": n, "url": schedule_link("", n, TV_GUIDE)} for c, n in subs],
        })
    return rows


def channel_count(rows, ratings=("strong", "good")):
    """Channels (main + sub-channels) from stations with one of these ratings."""
    return sum(1 + len(r["subs"]) for r in rows if r["rating"] in ratings)


def region_summary(rows):
    out = {}
    for r in rows:
        g = out.setdefault(r["region"], {"km": [], "x": 0.0, "y": 0.0})
        g["km"].append(r["km"])
        g["x"] += math.sin(math.radians(r["deg"]))
        g["y"] += math.cos(math.radians(r["deg"]))
    for g in out.values():
        deg = (math.degrees(math.atan2(g.pop("x"), g.pop("y"))) + 360) % 360
        g["deg"] = round(deg)
        g["dir"] = compass(deg)
        g["km"] = round(sum(g["km"]) / len(g["km"]))
    return out


# ---------------------------------------------------------------- services
SERVICES = [
    ("starlink", "Starlink installation", "icon-starlink.svg",
     "New! We install Starlink satellite internet kits, standard and compact. We find a spot with a clear "
     "view of the sky, mount the dish solidly on the roof, chimney, wall or a pole, run the cable neatly "
     "into the house and seal it, and set up the router where you get the best Wi-Fi. Already have a kit "
     "sitting on the ground or the deck? We can move it up to a proper mount."),
    ("hd-antenna", "HD antenna installation and repairs", "icon-antenna.png",
     "We install rooftop, attic, chimney and wall-mounted HD antennas, sized and aimed for your home, "
     "so you get every free channel your location can receive. Already have an antenna that has stopped "
     "working? We find out why and repair it, often without replacing the whole antenna."),
    ("satellite", "Satellite installation and relocations", "icon-satellite.png",
     "New dish installations, re-aims after storms, and moving your dish to a new spot on the house or "
     "to a new home. We mount it solidly, run tidy cable and peak the signal with professional meters."),
    ("service-calls", "In-home service calls", "icon-service-call.png",
     "Lost channels, pixelating picture or a \"no signal\" message? We come to your home, track down the "
     "problem (antenna, cable, splitter, amplifier or TV settings) and fix it on the spot whenever possible."),
    ("rotor", "Antenna rotor repair", "icon-rotor.png",
     "In Niagara, Toronto stations are to the north and Buffalo stations are to the south-east. A rotor "
     "lets one antenna turn to both. We repair and replace rotors and controllers, or set up a two-antenna "
     "system so you never need to turn anything."),
    ("hardware", "Repairs to all HD antenna hardware", "icon-hardware.png",
     "Bent elements, loose masts, rusted mounts, worn coax, failed amplifiers and splitters: we repair or "
     "replace any part of your antenna system, whoever installed it."),
    ("towers", "Tower repair and complete installation", "icon-tower.png",
     "For the best long-distance reception, a tower gets your antenna up high and clear of trees. We "
     "install new towers, repair and secure existing ones, and take down towers you no longer need."),
    ("multi-tv", "Multiple TV points hook-up", "icon-cable.png",
     "Watch free TV in every room. We run new cable, add splitters and distribution amplifiers where "
     "needed, and make sure every TV gets a strong, clean signal."),
    ("tv-setup", "HD TV setup", "icon-tv.png",
     "We connect and scan your TVs, set up the channel list, and show you how everything works, so "
     "you are watching as soon as we leave."),
    ("advice", "Expert advice", "icon-advice.png",
     "Not sure what you need? Call us. We have been doing this in Niagara since 1993 and will give you "
     "honest advice, even if the answer is a part you can install yourself."),
]

# ---------------------------------------------------------------- FAQ
FAQ = [
    ("Do you install Starlink?",
     "Yes. We professionally mount Starlink dishes, standard and compact, on roofs, chimneys, walls and poles, "
     "with a neat sealed cable run into the house and router setup. Bring your own kit, or ask us about "
     "getting one. Call 905-684-1900 or use the <a href=\"#quote\">quote form</a> with a photo of your house."),
    ("Is antenna TV really free?",
     "Yes. Once the antenna is installed there are no monthly fees. TV stations broadcast over the air "
     "for free in HD, and any modern TV with a built-in digital tuner can receive them."),
    ("How many channels can I get in Niagara?",
     "Niagara is one of the best spots in Canada for antenna TV. Most homes can receive stations from "
     "Toronto, Hamilton and Buffalo: about 60 channels in all when you count the extra sub-channels (2.2, 7.3 and so on), most of them free in Niagara with the right antenna. Try our "
     "<a href=\"#channels\">channel finder</a> for your town, or call us for a free signal check."),
    ("Do I need a special \"HD antenna\"?",
     "Any good outdoor antenna can receive HD broadcasts, but the right size and type for your "
     "location makes a big difference. We match the antenna to how far you are from the towers and "
     "which directions you need."),
    ("Indoor, attic or roof: which is best?",
     "An outdoor antenna on the roof or a mast almost always gets the most channels and the most "
     "reliable picture. Attic installs can work well in some homes. Indoor antennas are usually only "
     "good for the strongest nearby stations."),
    ("Can I get Toronto and Buffalo channels with one antenna?",
     "They are in different directions from Niagara (Toronto to the north, Buffalo to the south-east). "
     "We can install an antenna on a rotor that turns between them, or a two-antenna setup that receives "
     "both at once with nothing to turn."),
    ("Why is my picture pixelating or freezing?",
     "Common causes are a shifted antenna after a storm, water in the cable, a failing amplifier or "
     "splitter, or new trees in the signal path. A service call usually finds and fixes the problem quickly."),
    ("Do I need a new TV?",
     "No. Any TV with a digital (ATSC) tuner works, which includes almost every flat-screen TV sold in "
     "Canada in the last 15 years. Older TVs can use a small digital converter box."),
    ("Do you sell parts for do-it-yourself installs?",
     "Yes. We stock antennas, mounts, brackets, tripods, chimney straps, cable and fittings, and we are "
     "happy to give advice so you get it right the first time."),
    ("How much does it cost?",
     "Every home is different, so we give free quotes. Use the <a href=\"#quote\">quote form</a> (you can "
     "attach photos of your roof or current setup) or call us at 905-684-1900."),
    ("Which areas do you serve?",
     "St. Catharines and the whole Niagara Region, including Thorold, Niagara Falls, Niagara-on-the-Lake, "
     "Welland, Port Colborne, Fort Erie, Grimsby, Beamsville, Jordan, Wainfleet, Port Robinson, Fonthill, "
     "Fenwick and Pelham."),
]

DIY_BRANDS = ["Channel Master", "Antennas Direct", "Focus antennas", "EagleStar", "Antennacraft"]
DIY_PARTS = ["Antennas", "Brackets & wall mounts", "Tripods & masts", "Chimney straps",
             "Coax cable & connectors", "Splitters & amplifiers"]


# ---------------------------------------------------------------- "what's on" links per channel
# Official schedule pages / websites, checked Dec 2026. Channels not listed here
# fall back to the St. Catharines TV guide (TV_GUIDE in build.py).
SCHEDULE_LINKS = {
    # Buffalo main stations
    "WGRZ:NBC": "https://www.wgrz.com/",
    "WIVB:CBS": "https://www.wivb.com/",
    "WNLO:The CW": "https://www.cwtv.com/",
    "WKBW:ABC": "https://www.wkbw.com/",
    "WNED:PBS": "https://www.wned.org/",
    "WUTV:FOX": "https://wutv29.com/",
    "WPXJ:ION": "https://iontelevision.com/schedule",
    "WBBZ:MeTV": "https://www.wbbz.tv/",
    "WNYB:TCT": "https://www.tct.tv/",
    # Canadian stations
    "CBLT:CBC Television": "https://www.cbc.ca/programguide",
    "CFTO:CTV": "https://www.ctv.ca/",
    "CICA:TVO": "https://www.tvo.org/",
    "CBLFT:ICI Radio-Canada Télé": "https://ici.radio-canada.ca/tele",
    "CJMT:OMNI.2": "https://www.omnitv.ca/",
    "CIII:Global": "https://www.globaltv.com/",
    "CFMT:OMNI.1": "https://www.omnitv.ca/",
    "CITY:Citytv": "https://www.citytv.com/",
    "CHCH:CHCH": "https://www.chch.com/",
    "CITS:Yes TV": "https://www.yestv.com/",
    "CHCJ:CTV 2": "https://www.ctv.ca/",
    "CKVP:CTV 2": "https://www.ctv.ca/",
    # Sub-channel networks
    "Antenna TV": "https://www.antennatv.tv/",
    "True Crime Network": "https://www.truecrimenetworktv.com/",
    "Quest": "https://www.questtv.com/",
    "Oxygen": "https://www.oxygen.com/",
    "Comet": "https://www.comettv.com/",
    "Cozi TV": "https://www.cozitv.com/",
    "Rewind TV": "https://www.rewindtv.com/",
    "Bounce TV": "https://www.bouncetv.com/schedule/",
    "Grit": "https://www.grittv.com/",
    "ION Mystery": "https://ionmystery.com/#schedule",
    "HSN": "https://www.hsn.com/",
    "MovieSphere Gold": "https://moviespheregold.com/",
    "The Nest": "https://watchthenest.com/",
    "Create": "https://www.wned.org/",
    "PBS Kids": "https://pbskids.org/",
    "Roar": "https://www.watchroar.com/",
    "Charge!": "https://www.watchcharge.com/",
    "Court TV": "https://www.courttv.com/",
    "ION Plus": "https://ionplustv.com/schedule",
    "Game Show Central": "https://gameshowcentral.com/",
    "QVC": "https://www.qvc.com/",
    "Shop LC": "https://www.shoplc.com/",
    "Heroes & Icons": "https://www.heroesandicons.com/",
    "Story Television": "https://www.storytelevision.com/",
    "Daystar": "https://www.daystar.com/",
    "Dabl": "https://www.dabl.com/",
    "Start TV": "https://www.starttv.com/",
    "Catchy Comedy": "https://www.catchycomedy.com/",
    "Movies!": "https://www.moviestvnetwork.com/",
    "MeTV Toons": "https://www.metvtoons.com/",
    "getTV": "https://www.gettv.com/",
    "Buzzr": "https://www.buzzrplay.com/",
}


def schedule_link(call, net, fallback):
    return SCHEDULE_LINKS.get(f"{call}:{net}") or SCHEDULE_LINKS.get(net) or fallback
