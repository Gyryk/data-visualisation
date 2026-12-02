"""Build teammate observations from a Jolpica CSV dump using Python 3.10+.

Download the delayed CSV ZIP from https://api.jolpi.ca/data/dumps/download/
and run: python prepare_data.py path/to/dump.zip
Snapshot used for the coursework (SHA-256):
4782ab6eafefbbba5364b1280a5a77dc517f43c91b1df8a19b3cfd91303cd741

One output row represents one driver against one teammate in a single GP.
Each pairing appears twice, once from each driver's perspective. Race measures
require two finishers (status 0 or 1, including cars lapped at the flag).
Qualifying eligibility is independent of race eligibility. Only GP qualifying
counts, and each driver needs a recorded, non-deleted session-best lap. Early
seasons have incomplete qualifying coverage. An empty outcome is missing.
Age is completed years on race day. Prior starts include starts before 1996.
The displayed career window ends in 2025 even for drivers still racing.
"""

import argparse
import csv
import hashlib
import io
import itertools
import json
import zipfile
from collections import defaultdict
from datetime import date
from pathlib import Path


def table(archive, name):
    with archive.open(f"formula_one_{name}.csv") as stream:
        yield from csv.DictReader(io.TextIOWrapper(stream, encoding="utf-8"))


def index(archive, name):
    return {row["id"]: row for row in table(archive, name)}


def qualifying_keys(entries, sessions, timed_laps):
    """Smaller keys qualify ahead. Compare once per GP, independently of race status."""
    by_session = [(sessions[e["session_id"]], e) for e in entries]
    if not by_session or any(e["status"] in {"20", "40", "41"} for _, e in by_session):
        return None
    valid = [(s, e) for s, e in by_session if e["position"] and timed_laps.get(e["id"])]
    if not valid:
        return None
    if any(s["type"] == "QA" for s, _ in by_session):
        # The first six GPs of 2005 used the sum of two single-lap sessions.
        if len(valid) != 2:
            return None
        return (0, sum(timed_laps[e["id"]] for _, e in valid))
    # Knockout qualifying orders drivers by stage reached, then position within
    # that stage. A Q3 entrant with an earlier time can still be ranked in Q3.
    stages = {"QB": 1, "Q1": 1, "Q2": 2, "Q3": 3}
    return min((-stages[s["type"]], int(e["position"])) for s, e in by_session
               if e["position"])


def observations(archive):
    seasons = index(archive, "season")
    teams = index(archive, "team")
    drivers = index(archive, "driver")
    contracts = index(archive, "teamdriver")
    rounds = index(archive, "round")
    entrants = index(archive, "roundentry")
    sessions = index(archive, "session")
    race_results = {}
    qualifying = defaultdict(list)
    starters = defaultdict(set)
    participants = defaultdict(set)
    entries_by_team = defaultdict(set)
    for row in table(archive, "sessionentry"):
        session = sessions[row["session_id"]]
        weekend = rounds[session["round_id"]]
        if session["is_cancelled"] == "t" or weekend["is_cancelled"] == "t":
            continue
        entry_id = row["round_entry_id"]
        contract = contracts[entrants[entry_id]["team_driver_id"]]
        kind = session["type"]
        if kind == "R" and row["status"] not in {"30", "40", "41"}:
            starters[weekend["id"]].add(contract["driver_id"])
        year = int(seasons[weekend["season_id"]]["year"])
        if not 1996 <= year <= 2025:
            continue
        if kind == "R":
            race_results[entry_id] = row
        elif kind in {"QB", "QA", "Q1", "Q2", "Q3"}:
            qualifying[entry_id].append(row)
        else:
            continue
        entries_by_team[weekend["id"], contract["team_id"]].add(entry_id)
        participants[weekend["id"]].add(contract["driver_id"])

    qualifying_ids = {e["id"] for entries in qualifying.values() for e in entries}
    times = {}
    for lap in table(archive, "lap"):
        entry_id = lap["session_entry_id"]
        if (entry_id in qualifying_ids and lap["time"] and lap["is_deleted"] == "f"
                and lap["is_entry_fastest_lap"] == "t"):
            hours, minutes, seconds = lap["time"].split(":")
            ms = round(1000 * (int(hours) * 3600 + int(minutes) * 60 + float(seconds)))
            if ms > 0:
                times[entry_id] = min(times.get(entry_id, ms), ms)
    qual_keys = {k: qualifying_keys(v, sessions, times) for k, v in qualifying.items()}

    prior_starts = defaultdict(int)
    experience = {}
    for rnd in sorted(rounds.values(), key=lambda r: r["date"]):
        for driver in participants[rnd["id"]]:
            experience[rnd["id"], driver] = prior_starts[driver]
        for driver in starters[rnd["id"]]:
            prior_starts[driver] += 1

    for (round_id, team_id), entry_ids in entries_by_team.items():
        weekend = rounds[round_id]
        event_date = date.fromisoformat(weekend["date"])
        for left, right in itertools.combinations(sorted(entry_ids), 2):
            races = [race_results.get(k, {}) for k in (left, right)]
            race_ok = all(r.get("status") in {"0", "1"} and r.get("position") for r in races)
            qa, qb = qual_keys.get(left), qual_keys.get(right)
            qual_ok = qa is not None and qb is not None and qa != qb
            if not (race_ok or qual_ok):
                continue
            for me, mate in ((left, right), (right, left)):
                driver, teammate = [drivers[contracts[entrants[k]["team_driver_id"]]["driver_id"]]
                                    for k in (me, mate)]
                birth = date.fromisoformat(driver["date_of_birth"])
                age = event_date.year - birth.year - ((event_date.month, event_date.day) < (birth.month, birth.day))
                row = dict(season=int(seasons[weekend["season_id"]]["year"]), round=int(weekend["number"]),
                           grand_prix=weekend["name"], team=teams[team_id]["name"],
                           driver=driver["forename"] + " " + driver["surname"],
                           teammate=teammate["forename"] + " " + teammate["surname"],
                           age=age, prior_starts=experience.get((round_id, driver["id"])),
                           finish=None, teammate_finish=None, points=None, teammate_points=None,
                           race_ahead=None, qualifying_ahead=None, consistent=None)
                if race_ok:
                    own, other = race_results[me], race_results[mate]
                    row.update(finish=int(own["position"]), teammate_finish=int(other["position"]),
                               points=float(own["points"]), teammate_points=float(other["points"]),
                               race_ahead=int(int(own["position"]) < int(other["position"])),
                               consistent=int(int(own["position"]) <= int(other["position"]) + 1))
                if qual_ok:
                    row["qualifying_ahead"] = int(qual_keys[me] < qual_keys[mate])
                yield row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dump", type=Path)
    args = parser.parse_args()
    with zipfile.ZipFile(args.dump) as archive:
        rows = sorted(observations(archive), key=lambda r: (r["season"], r["round"], r["team"], r["driver"]))
    if {r["season"] for r in rows} != set(range(1996, 2026)) or not any(
        r["season"] == 2025 and r["round"] == 24 and r["race_ahead"] is not None for r in rows
    ):
        parser.error("A snapshot covering all 30 seasons through the final GP of 2025 is required.")
    target = Path(__file__).with_name("teammates.csv")
    with target.open("w", newline="", encoding="utf-8") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    # Inline the CSV in a followed Litvis document so the preview also works
    # after unzipping, without a web server or permission to fetch file:// URLs.
    numbers = [key for key in rows[0] if key not in ("grand_prix", "team", "driver", "teammate")]
    numeric_fields = ", ".join(json.dumps(key) for key in numbers)
    driver_names = ", ".join(json.dumps(name, ensure_ascii=False)
                             for name in sorted({r["driver"] for r in rows}))
    csv_text = target.read_text(encoding="utf-8").rstrip("\n")
    target.with_name("teammate_data.md").write_text(
        "---\nid: litvis\nnarrative-schemas:\n  - ../../lectures/narrative-schemas/project.yml\n"
        "elm:\n  dependencies:\n    gicentre/elm-vegalite: latest\n"
        "    elm/json: latest\n---\n\n```elm {l=hidden}\nimport Json.Encode\n"
        "import VegaLite exposing (..)\n```\n\n```elm {l=hidden}\n"
        f"driverNames : List String\ndriverNames =\n    [ {driver_names} ]\n\n\n"
        "observations : Data\nobservations =\n    dataFromJson (Json.Encode.string observationsCsv)\n"
        f"        [ csv, parse (List.map (\\field -> ( field, foNum )) [ {numeric_fields} ]) ]\n\n\n"
        f'observationsCsv : String\nobservationsCsv =\n    """{csv_text}"""\n```\n',
        encoding="utf-8")
    print(f"{len(rows):,} driver observations saved to {target.name}")
    print("Source ZIP SHA-256:", hashlib.sha256(args.dump.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
