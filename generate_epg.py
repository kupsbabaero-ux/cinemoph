import datetime
import xml.etree.ElementTree as ET
from pathlib import Path

CHANNEL_ID = "cinemo-ph"
CHANNEL_NAME = "CineMo! PH"
CHANNEL_ICON = "https://example.com/cinemo-ph.png"  # optional

TIMEZONE_OFFSET = "+0800"  # PHT (UTC+8)

# Format: (start_hour_24, start_minute, end_hour_24, end_minute, program_title)
WEEKDAY_BLOCKS = [
    (0, 0, 1, 0, "Cine Gigil"),
    (1, 0, 3, 0, "Cine Silip"),
    (3, 0, 4, 0, "Cine Serye Pre: Carlo J. Caparas' Panday"),
    (4, 0, 5, 0, "Cine Serye Pre: Wildflower"),
    (5, 0, 7, 0, "Super Morning Sine"),
    (7, 0, 9, 0, "Cine Takilya"),
    (9, 0, 11, 0, "Cine Komedya"),
    (11, 0, 13, 0, "Cine Saya"),
    (13, 0, 15, 0, "Cine Astig"),
    (15, 0, 17, 0, "Cine Kamao"),
    (17, 0, 19, 0, "Cine Tawanan"),
    (19, 0, 21, 0, "Cine Barako"),
    (21, 0, 23, 0, "Cine Aksyon"),
    (23, 0, 24, 0, "Cine Gigil"),
]

SATURDAY_BLOCKS = [
    (0, 0, 1, 0, "Cine Patok"),
    (1, 0, 3, 0, "Cine Silip"),
    (3, 0, 5, 0, "Super Morning Sine"),
    (5, 0, 7, 0, "Cine Una"),
    (7, 0, 9, 0, "Cine Sigaw"),
    (9, 0, 11, 0, "Cine Kilig"),
    (11, 0, 13, 0, "Cine Saya"),
    (13, 0, 15, 0, "Cine Matapang"),
    (15, 0, 17, 0, "Weekend Movie Bonding"),
    (17, 0, 19, 0, "CineMo Box Office"),
    (19, 0, 21, 0, "Dolphy Hari ng Komedya"),
    (21, 0, 23, 0, "Cine Maton"),
    (23, 0, 24, 0, "Cine Patok"),
]

SUNDAY_BLOCKS = [
    (0, 0, 1, 0, "Cine Patok"),
    (1, 0, 3, 0, "Cine Silip"),
    (3, 0, 5, 0, "Super Morning Sine"),
    (5, 0, 7, 0, "Cine Una"),
    (7, 0, 9, 0, "Cine Dekalibre"),
    (9, 0, 11, 0, "Cine Kilig"),
    (11, 0, 13, 0, "Cine Saya"),
    (13, 0, 15, 0, "Ang Alamat ni Agimat"),
    (15, 0, 17, 0, "Weekend Movie Bonding"),
    (17, 0, 19, 0, "CineMo Box Office"),
    (19, 0, 21, 0, "Markang Daboy"),
    (21, 0, 23, 0, "Cine Matapang"),
    (23, 0, 24, 0, "Cine Patok"),
]


def fmt_xmltv(dt: datetime.datetime) -> str:
    return dt.strftime("%Y%m%d%H%M%S") + f" {TIMEZONE_OFFSET}"


def get_blocks_for_weekday(weekday: int):
    if weekday == 5:  # Saturday
        return SATURDAY_BLOCKS
    if weekday == 6:  # Sunday
        return SUNDAY_BLOCKS
    return WEEKDAY_BLOCKS  # Monday-Friday


def main() -> None:
    tz = datetime.timezone(datetime.timedelta(hours=8))
    now_local = datetime.datetime.now(tz)
    day_start = now_local.replace(hour=0, minute=0, second=0, microsecond=0)

    tv = ET.Element("tv", attrib={"generator-info-name": "cinemo-ph-epg-action"})

    ch = ET.SubElement(tv, "channel", attrib={"id": CHANNEL_ID})
    display = ET.SubElement(ch, "display-name")
    display.text = CHANNEL_NAME
    icon = ET.SubElement(ch, "icon", attrib={"src": CHANNEL_ICON})
    icon.attrib["width"] = "512"

    # Generate 7 days starting from today (PHT)
    for day_offset in range(7):
        current_day = day_start + datetime.timedelta(days=day_offset)
        blocks = get_blocks_for_weekday(current_day.weekday())

        for start_h, start_m, end_h, end_m, title_text in blocks:
            start_dt = current_day + datetime.timedelta(hours=start_h, minutes=start_m)
            stop_dt = current_day + datetime.timedelta(hours=end_h, minutes=end_m)

            prog = ET.SubElement(
                tv,
                "programme",
                attrib={
                    "start": fmt_xmltv(start_dt),
                    "stop": fmt_xmltv(stop_dt),
                    "channel": CHANNEL_ID,
                },
            )
            title = ET.SubElement(prog, "title", attrib={"lang": "en"})
            title.text = title_text

    # Root output matching your repo structure
    out_path = Path("cinemo.xml")
    tree = ET.ElementTree(tv)
    ET.indent(tree, space="  ")
    tree.write(out_path, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    main()
