import json
import pathlib
from collections import defaultdict

PROJ_DIR = pathlib.Path(__file__).resolve().parents[1]
EXT_DIR = PROJ_DIR / "extracted"
BATCH_DIR = EXT_DIR / "review_batches"
BATCH_DIR.mkdir(parents=True, exist_ok=True)

SECTOR_MAP = {0: "Industry", 1: "Ecosystems", 2: "People", 3: "Science"}
RARITY_MAP = {0: "Basic", 1: "Advanced", 2: "Winning"}


def main():
    comp = json.loads((EXT_DIR / "i2_comparison.json").read_text(encoding="utf-8"))
    so = json.loads((EXT_DIR / "game_cards_so.json").read_text(encoding="utf-8"))

    by_term = {r["term"]: r for r in comp}
    by_term_ci = {r["term"].lower(): r for r in comp}

    # Map UpgradeCardSO by ID and by NameLocKey
    up_by_id = {c["Id"]: c for c in so["upgrade_cards"]}
    ev_by_id = {e["Id"]: e for e in so["event_cards"]}

    used_terms = set()

    # Batch 2: All 120 Upgrade Cards (Name + Flavour + Encyclopedia)
    b2_lines = ["# Batch 2: All 120 Upgrade Cards (Name + Flavour + Encyclopedia)\n"]
    for c in sorted(so["upgrade_cards"], key=lambda x: (x["SectorType"], x["Id"])):
        cid = c["Id"]
        sec = SECTOR_MAP.get(c["SectorType"], str(c["SectorType"]))
        rar = RARITY_MAP.get(c["Rarity"], str(c["Rarity"]))
        nk = c["NameLocKey"]
        ek = nk.replace("card_name", "card_enc_entry")
        fk = "flavour_texts/" + nk.split("/", 1)[-1]
        wk1 = "winning_conditions/winning_" + nk.split("/", 1)[-1]
        wk2 = "winning_conditions/winning_and_" + nk.split("/", 1)[-1]

        up_to = [up_by_id[uid]["NameLocKey"].split("/")[-1] for uid in c.get("UpgradesTo", []) if uid in up_by_id]
        b2_lines.append(f"## Card {cid} [{sec} | {rar}] Speed={c['Speed']} Emis={c['Emissions']} Time={c['UpgradeTime']}s UpTo={up_to}")
        for k in (nk, fk, ek, wk1, wk2):
            r = by_term_ci.get(k.lower())
            if r:
                used_terms.add(r["term"])
                b2_lines.append(f"- KEY: `{r['term']}`")
                b2_lines.append(f"  - EN: {json.dumps(r['en'], ensure_ascii=False)}")
                if r["v2"]:
                    b2_lines.append(f"  - V2: {json.dumps(r['v2'], ensure_ascii=False)}")
                if r["mt2026"] and r["mt2026"] != r["v2"]:
                    b2_lines.append(f"  - MT: {json.dumps(r['mt2026'], ensure_ascii=False)}")
        b2_lines.append("")

    (BATCH_DIR / "batch_02_upgrade_cards.md").write_text("\n".join(b2_lines), encoding="utf-8")

    # Batch 3: All 114 Event Cards (Name + Flavour)
    b3_lines = ["# Batch 3: All 114 Event Cards (Name + Flavour)\n"]
    for e in sorted(so["event_cards"], key=lambda x: x["Id"]):
        eid = e["Id"]
        nk = e["NameLocKey"]
        fk = "flavour_texts/" + nk.split("/", 1)[-1]
        b3_lines.append(f"## Event {eid} | Threshold={e['EmissionThreshold']} Rep={e['Repetition']} Time={e['Duration']}s")
        for k in (nk, fk):
            r = by_term_ci.get(k.lower())
            if r:
                used_terms.add(r["term"])
                b3_lines.append(f"- KEY: `{r['term']}`")
                b3_lines.append(f"  - EN: {json.dumps(r['en'], ensure_ascii=False)}")
                if r["v2"]:
                    b3_lines.append(f"  - V2: {json.dumps(r['v2'], ensure_ascii=False)}")
                if r["mt2026"] and r["mt2026"] != r["v2"]:
                    b3_lines.append(f"  - MT: {json.dumps(r['mt2026'], ensure_ascii=False)}")
        b3_lines.append("")

    (BATCH_DIR / "batch_03_event_cards.md").write_text("\n".join(b3_lines), encoding="utf-8")

    # Batch 1: All remaining terms (UI, Tutorials, Help, Encyclopedia General, Tips, Winning Conditions, Unused/Extra cards)
    b1_lines = ["# Batch 1: UI, Tutorials, Help, Tips, Tipping Points & Remaining Terms\n"]
    remaining = [r for r in comp if r["term"] not in used_terms]
    for r in sorted(remaining, key=lambda x: x["term"]):
        b1_lines.append(f"- KEY: `{r['term']}` (type={r['type']})")
        b1_lines.append(f"  - EN: {json.dumps(r['en'], ensure_ascii=False)}")
        if r["cs"] and not r["en"]:
            b1_lines.append(f"  - CS: {json.dumps(r['cs'], ensure_ascii=False)}")
        if r["v2"]:
            b1_lines.append(f"  - V2: {json.dumps(r['v2'], ensure_ascii=False)}")
        if r["mt2026"] and r["mt2026"] != r["v2"]:
            b1_lines.append(f"  - MT: {json.dumps(r['mt2026'], ensure_ascii=False)}")

    (BATCH_DIR / "batch_01_ui_and_other.md").write_text("\n".join(b1_lines), encoding="utf-8")

    print(f"Exported review batches:")
    print(f"  Used in Upgrade Cards : {len(used_terms)} (so far before events)")
    print(f"  Remaining in Batch 1  : {len(remaining)} / {len(comp)} total I2 terms")
    for fn in sorted(BATCH_DIR.glob("*.md")):
        print(f"  {fn.name}: {fn.stat().st_size} bytes, {len(fn.read_text(encoding='utf-8').splitlines())} lines")


if __name__ == "__main__":
    main()
