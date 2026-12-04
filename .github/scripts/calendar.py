import json
import sys
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET

calendar = json.load(sys.stdin)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
weeks = calendar["weeks"]
total = calendar["totalContributions"]
svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", viewBox="0 0 850 164", role="img")
ET.SubElement(svg, "title").text = f"过去一年共 {total} 次贡献"
ET.SubElement(svg, "rect", width="850", height="164", rx="8", fill="#0d1117")


def label(x, y, value, size=11):
    node = ET.SubElement(svg, "text", x=str(x), y=str(y), fill="#c9d1d9",
                         attrib={"font-size": str(size), "font-family": "sans-serif"})
    node.text = value


label(16, 24, f"过去一年 · {total} 次贡献", 16)
for row, day in [(1, "一"), (3, "三"), (5, "五")]:
    label(16, 59 + row * 15, day)
colors = ["#21262d", "#0e4429", "#006d32", "#26a641", "#39d353"]
levels = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]
for column, week in enumerate(weeks):
    x = 40 + 15 * column
    for day in week["contributionDays"]:
        when = date.fromisoformat(day["date"])
        if when.day == 1:
            label(x, 44, f"{when.month}月")
        y = 50 + ((when.weekday() + 1) % 7) * 15
        cell = ET.SubElement(svg, "rect", x=str(x), y=str(y), width="12", height="12",
                             rx="2", fill=colors[levels.index(day["contributionLevel"])])
        ET.SubElement(cell, "title").text = f'{when} · {day["contributionCount"]} 次贡献'
Path("assets/contributions.svg").write_bytes(ET.tostring(svg, encoding="utf-8"))
