import json
import os
import pathlib
import UnityPy
from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator
from UnityPy.helpers import TypeTreeHelper

TypeTreeHelper.read_typetree_boost = False

PROJ_DIR = pathlib.Path(__file__).resolve().parents[1]
EXT_DIR = PROJ_DIR / "extracted"
GAME_DIR = pathlib.Path(os.environ["BEECARBONIZE_DIR"])
DATA_DIR = GAME_DIR / "Beecarbonize_Data"


def main():
    i2 = json.loads((EXT_DIR / "i2_languages_raw.json").read_text(encoding="utf-8"))
    scene_audit = json.loads((EXT_DIR / "scene_text_audit.json").read_text(encoding="utf-8"))
    terms = {t["Term"]: t["Languages"][0] for t in i2["mSource"]["mTerms"]}

    print("=== Help & Tutorial terms in I2 ===")
    for k, v in sorted(terms.items()):
        if k.startswith("help/") or k.startswith("tutorials/"):
            print(f"  {k:40s} => {v[:80]!r}")

    print("\n=== Inspecting the 6 missing-key GameObjects in level1 & level4 ===")
    for fname in ("level1", "level4"):
        sdata = scene_audit[fname]
        t_by_path = {t["go_path"]: t for t in sdata["texts"]}
        for loc in sdata["localizes"]:
            if loc["mTerm"].lower() not in {k.lower() for k in terms}:
                t = t_by_path.get(loc["go_path"])
                print(f"  [{fname}] {loc['go_path']} | mTerm={loc['mTerm']!r} | TMP_text={t['text'] if t else None!r}")
        for tt in sdata["tutorial_texts"]:
            term = tt["data"].get("Term", "")
            if term and term.lower() not in {k.lower() for k in terms}:
                t = t_by_path.get(tt["go_path"])
                print(f"  [{fname}] {tt['go_path']} | TutTerm={term!r} | TMP_text={t['text'] if t else None!r}")

    # Check active hierarchy for all unlocalized texts in level0..4
    print("\n=== Checking GameObject active state for ALL unlocalized non-empty texts ===")
    for fname in ("level0", "level1", "level2", "level3", "level4"):
        env = UnityPy.load(str(DATA_DIR / fname))
        go_active = {}
        go_names = {}
        parent_map = {}
        go_to_tf = {}
        for obj in env.objects:
            if obj.type.name == "GameObject":
                tt = obj.read_typetree()
                go_active[obj.path_id] = bool(tt.get("m_IsActive", 0))
                go_names[obj.path_id] = tt.get("m_Name", "")
            elif obj.type.name in ("Transform", "RectTransform"):
                tt = obj.read_typetree()
                go_pid = tt.get("m_GameObject", {}).get("m_PathID", 0)
                par_pid = tt.get("m_Father", {}).get("m_PathID", 0)
                parent_map[obj.path_id] = (go_pid, par_pid)
                go_to_tf[go_pid] = obj.path_id

        def active_chain(go_pid):
            chain = []
            tf = go_to_tf.get(go_pid, 0)
            visited = set()
            while tf and tf not in visited:
                visited.add(tf)
                g, par = parent_map.get(tf, (0, 0))
                chain.append((go_names.get(g, ""), go_active.get(g, False)))
                tf = par
            return list(reversed(chain))

        print(f"\n--- {fname} ({scene_audit[fname]['scene_name']}) ---")
        for t in scene_audit[fname]["texts"]:
            if not t["localize"] and not t["tutorial_text"] and str(t["text"]).strip():
                ch = active_chain(t["go_pid"])
                all_act = all(a for _, a in ch)
                chain_str = "/".join(f"{n}{'' if a else '[OFF]'}" for n, a in ch)
                print(f"  all_active={str(all_act):5s} | {chain_str} => {t['text'][:90]!r}")


if __name__ == "__main__":
    main()
