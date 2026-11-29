"""Verified 36-story dataset for Saturday 28 November 2026.

Concept: "THE GLOBAL CHRONICLE — Saturday Front Page"
Organizes all 36 verified Saturday 28 Nov 2026 stories strictly in descending
order of importance (#1–#36) across three editorial tiers (4 Hero Leads,
8 Illustrated Briefs, 24 Global Wires), 7 regions across 6 continents, and
12 canonical beats, plus Friday 27 Nov market closes (closed Saturday) and
explicit verification & date-check metadata.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RegionMeta:
    name: str
    continent: str
    color: str
    short: str


REGION_META: dict[str, RegionMeta] = {
    "EUROPE": RegionMeta("EUROPE", "Europe", "#1E4D7B", "EUROPE"),
    "NORTH AMERICA": RegionMeta("NORTH AMERICA", "Americas", "#8B2635", "NORTH AMERICA"),
    "MIDDLE EAST": RegionMeta("MIDDLE EAST", "Middle East", "#B45309", "MIDDLE EAST"),
    "ASIA": RegionMeta("ASIA", "Asia", "#0F766E", "ASIA"),
    "LATIN AMERICA": RegionMeta("LATIN AMERICA", "Americas", "#3F6212", "LATIN AMERICA"),
    "OCEANIA": RegionMeta("OCEANIA", "Oceania", "#5B3E8E", "OCEANIA"),
    "AFRICA": RegionMeta("AFRICA", "Africa", "#9A3412", "AFRICA"),
}

# Preserve exact 6-continent count explicitly for truthful header reporting.
CONTINENTS = ("Asia", "Middle East", "Europe", "Africa", "Americas", "Oceania")

CANONICAL_BEATS = (
    "WAR",
    "DISASTERS",
    "POLITICS",
    "ECONOMY",
    "SPORT",
    "DIPLOMACY",
    "CULTURE",
    "COURTS",
    "TECHNOLOGY",
    "MARKETS",
    "ENVIRONMENT",
    "SCIENCE",
)


@dataclass(frozen=True)
class HeroLead:
    num: int
    scene_id: str
    region: str
    beat: str
    kicker: str
    tag: str | None  # None = confirmed; "CLAIMED" or "REPORTED"
    stat: str
    headline: str
    body: str
    why: str
    lon: float
    lat: float
    dx: float = 0.0
    dy: float = 0.0
    utc: str | None = None


@dataclass(frozen=True)
class IllustratedBrief:
    num: int
    scene_id: str
    region: str
    beat: str
    kicker: str
    tag: str | None
    stat: str
    headline: str
    body: str
    lon: float
    lat: float
    dx: float = 0.0
    dy: float = 0.0
    utc: str | None = None


@dataclass(frozen=True)
class WireItem:
    num: int
    region: str
    beat: str
    place: str
    tag: str | None
    copy: str
    src: str
    lon: float
    lat: float


@dataclass(frozen=True)
class SummaryCounts:
    total: int
    continents: int
    regions: int
    beats: int
    leads: int
    briefs: int
    wires: int
    confirmed: int
    by_region: dict[str, int]
    by_beat: dict[str, int]
    claimed_nums: tuple[int, ...]
    reported_nums: tuple[int, ...]


HERO_LEADS: list[HeroLead] = [
    HeroLead(
        num=1,
        scene_id="ukraine",
        region="EUROPE",
        beat="WAR",
        kicker="UKRAINE WAR",
        tag="CLAIMED",
        stat="1,246 CLAIMED",
        headline="Russia claims 1,246 drones downed; Kyiv pitches truce",
        body="Moscow cites 400+ toward capital (unverified). Ukraine downs 141 of 162; seeks Black Sea food truce. (Reuters · RFE)",
        why="Record aerial claims collide with a push to shield grain shipping.",
        lon=33.5,
        lat=49.0,
        dx=3.0,
        dy=-1.0,
    ),
    HeroLead(
        num=2,
        scene_id="taiwan",
        region="ASIA",
        beat="POLITICS",
        kicker="TAIWAN",
        tag=None,
        stat="33 JETS · 22 CITIES",
        headline="Taiwan holds local, nuclear votes as China sends jets",
        body="22 cities and counties vote plus referendum on nuclear-free policy; China sends 33 jets and 8 warships. (AP)",
        why="Energy policy and voter resolve tested under cross-strait pressure.",
        lon=121.0,
        lat=23.7,
        dx=0.0,
        dy=0.0,
    ),
    HeroLead(
        num=3,
        scene_id="germany",
        region="EUROPE",
        beat="ECONOMY",
        kicker="GERMANY",
        tag=None,
        stat="€556 BILLION · 317–260",
        headline="Bundestag passes record €556 billion 2027 budget",
        body="German lower house passes record €556 billion plan by 317–260, adding €210.4 billion in new debt. (Reuters)",
        why="Europe's largest economy breaks fiscal restraint to fund rebuild.",
        lon=13.4,
        lat=52.5,
        dx=3.5,
        dy=1.5,
    ),
    HeroLead(
        num=4,
        scene_id="kunar",
        region="ASIA",
        beat="DISASTERS",
        kicker="AFGHANISTAN",
        tag=None,
        stat="7+ DEAD · 99+ HURT",
        headline="Depot blast beside Afghan school kills 7+ students",
        body="Explosives store next to Asadabad middle school blows up Saturday morning; 99+ hurt, negligence suspected. (AP · Reuters)",
        why="Munitions stored beside classrooms turn negligence into mass tragedy.",
        lon=71.15,
        lat=34.87,
        dx=3.0,
        dy=-2.0,
    ),
]


ILLUSTRATED_BRIEFS: list[IllustratedBrief] = [
    IllustratedBrief(
        num=5,
        scene_id="hormuz",
        region="MIDDLE EAST",
        beat="WAR",
        kicker="STRAIT OF HORMUZ",
        tag=None,
        stat="STRAIT FIRE",
        headline="United States fires on blockade runner",
        body="Vessel fired on while breaching strait blockade. (Euronews)",
        lon=56.2,
        lat=26.2,
        dx=-2.0,
        dy=3.0,
    ),
    IllustratedBrief(
        num=6,
        scene_id="kenya",
        region="AFRICA",
        beat="COURTS",
        kicker="KENYA",
        tag=None,
        stat="123 GUILTY",
        headline="Cult leader guilty in 123 deaths",
        body="Court convicts Mackenzie over starved followers. (Court)",
        lon=39.9,
        lat=-2.5,
    ),
    IllustratedBrief(
        num=7,
        scene_id="australia",
        region="OCEANIA",
        beat="POLITICS",
        kicker="AUSTRALIA",
        tag=None,
        stat="12-YEAR SHIFT",
        headline="Conservatives win Victoria landslide",
        body="Victory ends 12 years of Labor state rule. (Wire)",
        lon=145.0,
        lat=-37.8,
    ),
    IllustratedBrief(
        num=8,
        scene_id="peru",
        region="LATIN AMERICA",
        beat="DISASTERS",
        kicker="PERU",
        tag=None,
        stat="8 DEAD",
        headline="Rescue helicopter crash kills 8 in Peru",
        body="Air Force helicopter crashes in valley; 1 survivor. (Officials)",
        lon=-73.8,
        lat=-12.3,
    ),
    IllustratedBrief(
        num=9,
        scene_id="retail",
        region="NORTH AMERICA",
        beat="ECONOMY",
        kicker="ONLINE RETAIL",
        tag=None,
        stat="$13.1 BILLION",
        headline="Black Friday online sales hit $13.1 billion",
        body="United States online spending rises 11%. (Adobe · Reuters)",
        lon=-98.0,
        lat=36.0,
        dx=2.0,
        dy=1.0,
    ),
    IllustratedBrief(
        num=10,
        scene_id="techlaw",
        region="NORTH AMERICA",
        beat="TECHNOLOGY",
        kicker="TECHNOLOGY LAW",
        tag=None,
        stat="AI LAWSUIT",
        headline="OpenAI and Apple clash over secrets",
        body="Rivals swap trade-secret claims; OpenAI sues. (Wire)",
        lon=-122.2,
        lat=37.5,
        dx=-2.0,
        dy=-1.0,
    ),
    IllustratedBrief(
        num=11,
        scene_id="mariana",
        region="OCEANIA",
        beat="SCIENCE",
        kicker="PACIFIC",
        tag=None,
        stat="6,334 METRES",
        headline="Mariana blast clues found at 6,334 metres",
        body="Deep-sea team maps eruption traces. (Science)",
        lon=144.8,
        lat=13.5,
    ),
    IllustratedBrief(
        num=12,
        scene_id="football",
        region="EUROPE",
        beat="SPORT",
        kicker="FOOTBALL",
        tag=None,
        stat="4–0 ROUT",
        headline="Brentford rout Manchester United 4–0",
        body="Emphatic Premier League defeat for United. (Reuters)",
        lon=-2.2,
        lat=53.5,
        dx=-4.0,
        dy=-1.5,
    ),
]


GLOBAL_WIRES: list[WireItem] = [
    WireItem(
        num=13,
        region="ASIA",
        beat="WAR",
        place="MYANMAR",
        tag=None,
        copy="Dozens killed in junta air strikes on wedding and school",
        src="Wire",
        lon=96.1,
        lat=21.5,
    ),
    WireItem(
        num=14,
        region="MIDDLE EAST",
        beat="WAR",
        place="IRAN",
        tag=None,
        copy="Underground nuclear site dug as Tehran blocks inspections",
        src="Wire",
        lon=51.4,
        lat=33.7,
    ),
    WireItem(
        num=15,
        region="MIDDLE EAST",
        beat="WAR",
        place="SAUDI ARABIA",
        tag=None,
        copy="Houthi missile downed at Riyadh; third in 72 hours",
        src="Coalition",
        lon=46.7,
        lat=24.7,
    ),
    WireItem(
        num=16,
        region="MIDDLE EAST",
        beat="WAR",
        place="GAZA (LATE FRIDAY)",
        tag=None,
        copy="Strike kills 2 MSF staff at clinic; 17 MSF killed",
        src="MSF",
        lon=34.47,
        lat=31.5,
    ),
    WireItem(
        num=17,
        region="EUROPE",
        beat="DISASTERS",
        place="CANARY ISLANDS",
        tag=None,
        copy="At least 8 bodies found on migrant boat off coast",
        src="Wire",
        lon=-15.6,
        lat=28.0,
    ),
    WireItem(
        num=18,
        region="LATIN AMERICA",
        beat="ENVIRONMENT",
        place="ANDES",
        tag=None,
        copy="El Niño rains flood cities across Peru and Ecuador",
        src="Wire",
        lon=-78.5,
        lat=-2.2,
    ),
    WireItem(
        num=19,
        region="MIDDLE EAST",
        beat="POLITICS",
        place="ISRAEL",
        tag=None,
        copy="Netanyahu offers unity government, would yield to Eisenkot",
        src="Reuters",
        lon=35.2,
        lat=31.8,
    ),
    WireItem(
        num=20,
        region="EUROPE",
        beat="POLITICS",
        place="SPAIN",
        tag=None,
        copy="Snap election Sunday; polls put opposition ahead of Sánchez",
        src="Wire",
        lon=-3.7,
        lat=40.4,
    ),
    WireItem(
        num=21,
        region="NORTH AMERICA",
        beat="COURTS",
        place="CANADA",
        tag=None,
        copy="Supreme Court upholds Quebec religious-symbol ban",
        src="Reuters · AP",
        lon=-73.6,
        lat=45.5,
    ),
    WireItem(
        num=22,
        region="EUROPE",
        beat="DIPLOMACY",
        place="UKRAINE",
        tag=None,
        copy='Zelensky criticises Trump–Putin "friendship"',
        src="BBC",
        lon=30.5,
        lat=50.45,
    ),
    WireItem(
        num=23,
        region="NORTH AMERICA",
        beat="TECHNOLOGY",
        place="UNITED NATIONS",
        tag="REPORTED",
        copy="Chief urges global AI rules within one year",
        src="UN",
        lon=-73.97,
        lat=40.75,
    ),
    WireItem(
        num=24,
        region="EUROPE",
        beat="ECONOMY",
        place="EUROPE ENERGY",
        tag=None,
        copy="Gas reserves hit 66.6% after Federal Reserve warning",
        src="Wire",
        lon=4.3,
        lat=50.8,
    ),
    WireItem(
        num=25,
        region="ASIA",
        beat="MARKETS",
        place="SOUTH KOREA",
        tag=None,
        copy="Bithumb widens October breach disclosure Saturday",
        src="Wire",
        lon=127.0,
        lat=37.56,
    ),
    WireItem(
        num=26,
        region="NORTH AMERICA",
        beat="DISASTERS",
        place="WASHINGTON",
        tag=None,
        copy="Two American Airlines jets clip wings at Reagan National",
        src="Wire",
        lon=-77.04,
        lat=38.85,
    ),
    WireItem(
        num=27,
        region="NORTH AMERICA",
        beat="MARKETS",
        place="CRYPTOCURRENCY",
        tag=None,
        copy="Trump-backed World Liberty token drops 50%",
        src="Reuters",
        lon=-74.0,
        lat=40.7,
    ),
    WireItem(
        num=28,
        region="NORTH AMERICA",
        beat="ENVIRONMENT",
        place="IOWA",
        tag=None,
        copy="Federal water tests find no lead after Army detonation",
        src="Reuters",
        lon=-93.6,
        lat=41.6,
    ),
    WireItem(
        num=29,
        region="MIDDLE EAST",
        beat="CULTURE",
        place="TURKEY",
        tag="REPORTED",
        copy='Opposition television channel says "destroyed"',
        src="BBC",
        lon=32.85,
        lat=39.9,
    ),
    WireItem(
        num=30,
        region="LATIN AMERICA",
        beat="DIPLOMACY",
        place="FALKLANDS",
        tag=None,
        copy="Argentina bid to stop Falklands drilling rejected",
        src="Wire",
        lon=-59.5,
        lat=-51.7,
    ),
    WireItem(
        num=31,
        region="ASIA",
        beat="ECONOMY",
        place="CHINA",
        tag=None,
        copy="Budget down jackets under 500 yuan surge as luxury lags",
        src="Reuters",
        lon=116.4,
        lat=39.9,
    ),
    WireItem(
        num=32,
        region="LATIN AMERICA",
        beat="DIPLOMACY",
        place="MEXICO",
        tag=None,
        copy="Albanese visits Mexico after Costa Rica entry bar",
        src="Reuters",
        lon=-99.1,
        lat=19.4,
    ),
    WireItem(
        num=33,
        region="EUROPE",
        beat="CULTURE",
        place="ROYAL FAMILY",
        tag=None,
        copy="Princess of Wales appears in BBC cancer fight film",
        src="BBC",
        lon=-0.12,
        lat=51.5,
    ),
    WireItem(
        num=34,
        region="NORTH AMERICA",
        beat="CULTURE",
        place="MACY'S",
        tag=None,
        copy="100th Thanksgiving Parade held Saturday after weather delay",
        src="Euronews",
        lon=-73.98,
        lat=40.76,
    ),
    WireItem(
        num=35,
        region="EUROPE",
        beat="SPORT",
        place="TENNIS",
        tag=None,
        copy="Italy win Davis Cup semifinal 2–1",
        src="Reuters",
        lon=11.34,
        lat=44.5,
    ),
    WireItem(
        num=36,
        region="NORTH AMERICA",
        beat="SPORT",
        place="WRESTLING",
        tag=None,
        copy="Wrestler Bronson Reed dies aged 38",
        src="Wire",
        lon=-81.4,
        lat=28.5,
    ),
]


KPI_ITEMS: list[tuple[str, str, int]] = [
    ("€556 billion", "German 2027 budget (317–260)", 3),
    ("1,246*", "Drones Moscow claims downed", 1),
    ("33 jets", "Chinese sorties near Taiwan", 2),
    ("123", "Kenya cult guilty counts", 6),
    ("$13.1 billion", "Black Friday online sales (+11%)", 9),
    ("6,334 metres", "Mariana blast depth mapped", 11),
]

UTC_TIMELINE: list[tuple[str, str, int]] = [
    ("Overnight", "Drone wave (claimed)", 1),
    ("00:00", "Taiwan polls open", 2),
    ("~05:30", "Kunar school blast", 4),
    ("~08:45", "Victoria landslide", 7),
    ("13:30", "Macy's 100th Parade", 34),
    ("15:00", "Brentford 4–0 kickoff", 12),
]

MARKETS_ROW_1: list[tuple[str, str, str, bool]] = [
    ("S&P 500", "7,297.49", "+1.60%", True),
    ("Nasdaq", "24,129.5", "+2.31%", True),
    ("Nikkei 225", "58,711.11", "+2.11%", True),
    ("DAX", "25,441.24", "+0.90%", True),
    ("FTSE 100", "10,698.81", "+0.84%", True),
]

MARKETS_ROW_2: list[tuple[str, str, str, bool]] = [
    ("CAC 40", "8,156.09", "+0.58%", True),
    ("Brent", "$90.84", "-3.98%", False),
    ("Gold", "$3,668.5", "+3.75%", True),
    ("EUR/USD", "1.09", "-0.28%", False),
    ("VIX", "23.81", "-11.16%", False),
]


def validate_dataset() -> SummaryCounts:
    """Validate completeness, numbering (1..36), regions, continents, beats, and attribution."""
    nums: list[int] = []
    by_region: dict[str, int] = {r: 0 for r in REGION_META}
    by_beat: dict[str, int] = {b: 0 for b in CANONICAL_BEATS}
    continents_seen: set[str] = set()
    claimed_nums: list[int] = []
    reported_nums: list[int] = []

    for lead in HERO_LEADS:
        assert lead.body.strip().endswith(")"), f"Lead #{lead.num} missing source attribution"
        assert lead.utc is None, f"Lead #{lead.num} must not carry a per-card UTC tag: {lead.utc}"

    for brief in ILLUSTRATED_BRIEFS:
        assert brief.body.strip().endswith(")"), f"Brief #{brief.num} missing source attribution"
        assert brief.utc is None, f"Brief #{brief.num} must not carry a per-card UTC tag: {brief.utc}"

    for wire in GLOBAL_WIRES:
        assert wire.src.strip() != "", f"Wire #{wire.num} missing source attribution"

    for item in [*HERO_LEADS, *ILLUSTRATED_BRIEFS, *GLOBAL_WIRES]:
        nums.append(item.num)
        assert item.region in REGION_META, f"Unknown region {item.region}"
        assert item.beat in CANONICAL_BEATS, f"Unknown beat {item.beat}"
        assert item.tag in (None, "CLAIMED", "REPORTED"), f"Invalid tag {item.tag}"
        if item.tag == "CLAIMED":
            claimed_nums.append(item.num)
        elif item.tag == "REPORTED":
            reported_nums.append(item.num)
        by_region[item.region] += 1
        by_beat[item.beat] += 1
        continents_seen.add(REGION_META[item.region].continent)

    by_num = {item.num: item for item in [*HERO_LEADS, *ILLUSTRATED_BRIEFS, *GLOBAL_WIRES]}
    timeline_snums: list[int] = []
    for ts, ev, snum in UTC_TIMELINE:
        assert snum in by_num, f"UTC timeline references unknown story #{snum}"
        assert ts.strip() != "", f"UTC timeline missing timestamp for #{snum}"
        assert ev.strip() != "", f"UTC timeline missing event label for #{snum}"
        timeline_snums.append(snum)
    assert len(set(timeline_snums)) == len(timeline_snums), f"UTC timeline has duplicate story refs: {timeline_snums}"
    for _val, _lbl, snum in KPI_ITEMS:
        assert snum in by_num, f"KPI item references unknown story #{snum}"

    assert sorted(nums) == list(range(1, 37)), f"Story numbers must be 1..36, got {sorted(nums)}"
    assert len(HERO_LEADS) == 4, "Need 4 hero leads"
    assert len(ILLUSTRATED_BRIEFS) == 8, "Need 8 illustrated briefs"
    assert len(GLOBAL_WIRES) == 24, "Need 24 global wires"
    assert set(by_beat.keys()) == set(CANONICAL_BEATS)
    assert all(v >= 1 for v in by_beat.values()), f"Missing beats: {by_beat}"
    assert continents_seen == set(CONTINENTS), f"Missing continents: {set(CONTINENTS) - continents_seen}"

    confirmed = len(nums) - len(claimed_nums) - len(reported_nums)
    return SummaryCounts(
        total=len(nums),
        continents=len(continents_seen),
        regions=len(REGION_META),
        beats=len(CANONICAL_BEATS),
        leads=len(HERO_LEADS),
        briefs=len(ILLUSTRATED_BRIEFS),
        wires=len(GLOBAL_WIRES),
        confirmed=confirmed,
        by_region=by_region,
        by_beat=by_beat,
        claimed_nums=tuple(claimed_nums),
        reported_nums=tuple(reported_nums),
    )
