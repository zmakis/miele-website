"""Shared data for the Miele site generator: towns, TV stations, services, FAQ."""
import math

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
    "cn":       ("CN Tower, Toronto", 43.6426, -79.3871),
    "hamilton": ("CHCH tower, Hamilton", 43.3033, -79.9619),
    "fonthill": ("Fonthill", 43.040, -79.282),
    "grand":    ("Grand Island, NY", 43.030, -78.950),
    "colden":   ("Colden, NY", 42.657, -78.626),
    "bennington": ("Bennington, NY", 42.850, -78.400),
    "springville": ("Springville, NY", 42.510, -78.670),
}

# virtual channel, call sign, network, site, power factor (1 = full power;
# lower = weaker signal, so it behaves as if further away)
STATIONS = [
    # Toronto
    ("5.1",  "CBLT",  "CBC Television",        "cn", 1.0),
    ("9.1",  "CFTO",  "CTV",                   "cn", 0.75),
    ("19.1", "CICA",  "TVO",                   "cn", 1.0),
    ("25.1", "CBLFT", "ICI Radio-Canada Télé", "cn", 1.0),
    ("40.1", "CJMT",  "OMNI.2",                "cn", 0.7),
    ("41.1", "CIII",  "Global",                "cn", 1.0),
    ("47.1", "CFMT",  "OMNI.1",                "cn", 0.7),
    ("57.1", "CITY",  "Citytv",                "cn", 0.85),
    # Hamilton
    ("11.1", "CHCH",  "CHCH",                  "hamilton", 1.0),
    ("14.1", "CITS",  "Yes TV",                "hamilton", 0.8),
    # Niagara
    ("42.1", "CKVP",  "CTV 2",                 "fonthill", 0.6),
    # Buffalo
    ("2.1",  "WGRZ",  "NBC",                   "grand", 1.0),
    ("4.1",  "WIVB",  "CBS",                   "colden", 1.0),
    ("7.1",  "WKBW",  "ABC",                   "colden", 1.0),
    ("17.1", "WNED",  "PBS",                   "grand", 0.85),
    ("23.1", "WNLO",  "The CW",                "colden", 1.0),
    ("29.1", "WUTV",  "FOX",                   "grand", 1.0),
    ("49.1", "WNYO",  "MyNetworkTV",           "grand", 0.8),
    ("51.1", "WPXJ",  "ION",                   "bennington", 0.9),
    ("67.1", "WBBZ",  "MeTV",                  "springville", 0.6),
]

REGION = {"cn": "Toronto", "hamilton": "Hamilton", "fonthill": "Niagara",
          "grand": "Buffalo", "colden": "Buffalo", "bennington": "Buffalo",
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
    for vc, call, net, site, power in STATIONS:
        _, slat, slon = SITES[site]
        d = distance_km(lat, lon, slat, slon)
        eff = d / (power ** 0.5)
        b = bearing(lat, lon, slat, slon)
        rows.append({
            "ch": vc, "call": call, "net": net, "region": REGION[site],
            "km": round(d), "dir": compass(b), "deg": round(b),
            "rating": rating(eff),
        })
    return rows


def region_summary(rows):
    out = {}
    for r in rows:
        g = out.setdefault(r["region"], {"km": [], "dir": r["dir"], "deg": r["deg"]})
        g["km"].append(r["km"])
    for g in out.values():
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
     "Toronto, Hamilton and Buffalo, often 20 or more main channels plus extra sub-channels. Try our "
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
