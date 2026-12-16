import re
# Developer groups, by the lienholder / plaintiff / resort named in the notice. First match by position wins.
# Brand affiliation of a group is stated in REPORT.md with its basis; the notices themselves name only the entity.
DEVS = [
 ('DISNEY', r"PALM FINANCIAL|Palm Financial|Disney|DISNEY|Copper Creek|Bay Lake Tower|Boulder Ridge"),
 ('MVW_VISTANA_SHERATON', r"VISTANA|Vistana|SHERATON|Sheraton|WESTIN|Westin|FLEX VACATIONS|Flex Vacations|FLEX COLLECTION|Flex Collection|VSE "),
 ('MVW_HYATT', r"HPC |HPC,|HPC’|HPC Owners|HPC Developer|HYATT|Hyatt|Windward Pointe"),
 ('SAME_TRUSTEE_AFFIL_UNKNOWN', r"BELLA FLORIDA|Bella Florida|AMELIA RESORT|Amelia Resort|ST\. AUGUSTINE RESORT|St\. Augustine Resort|VILLAGES KEY WEST|Villages Key West"),
 ('MARRIOTT_MORI', r"MARRIOTT|Marriott|Grande Vista|Cypress Harbour|Harbour Lake|Sabal Palms|Royal Palms"),
 ('HOLIDAY_INN_CLUB', r"HOLIDAY INN CLUB|Holiday Inn Club|ORANGE LAKE|Orange Lake|Silverleaf|SILVERLEAF"),
 ('HGV_DIAMOND_BLUEGREEN', r"HILTON GRAND|Hilton Grand|HILTON RESORTS|Hilton Resorts|Grand Vacations|DIAMOND RESORTS|Diamond Resorts|BLUEGREEN|Bluegreen|Tuscany Village|Parkway International|Liki Tiki|Grande Villas|Cypress Pointe|Sunterra|Polo Towers"),
 ('WESTGATE', r"WESTGATE|Westgate|Central Florida Investments|CENTRAL FLORIDA INVESTMENTS"),
 ('WYNDHAM_TNL', r"WYNDHAM|Wyndham|Travel \+ Leisure|TRAVEL \+ LEISURE|Bonnet Creek|Fairfield|FAIRFIELD|Shell Vacations"),
 ('OTHER_TIMESHARE', r"Festiva|FESTIVA|Mystic Dunes|Vacation Village|Club Sevilla|Lake Buena Vista Resort|Seawalk|Tropical Palms"),
]
CDEVS = [(d, re.compile(r)) for d, r in DEVS]
def developer(zone):
    best = None
    for d, rx in CDEVS:
        m = rx.search(zone)
        if m and (best is None or m.start() < best[1]): best = (d, m.start())
    return best[0] if best else 'UNMATCHED'
