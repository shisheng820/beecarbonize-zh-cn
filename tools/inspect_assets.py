import os
import pathlib
import UnityPy
from collections import Counter

DATA_DIR = pathlib.Path(os.environ["BEECARBONIZE_DIR"]) / "Beecarbonize_Data"

def main():
    # Check TypeTreeGenerator availability
    try:
        from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator
        print("TypeTreeGenerator class available!")
    except Exception as e:
        print("TypeTreeGenerator import:", e)

    ggm = UnityPy.load(str(DATA_DIR / "globalgamemanagers"), str(DATA_DIR / "globalgamemanagers.assets"))
    scripts = {}
    for obj in ggm.objects:
        if obj.type.name == "MonoScript":
            tt = obj.read_typetree(check_read=False)
            ns = tt.get("m_Namespace", "")
            cn = tt.get("m_ClassName", "")
            full = f"{ns}.{cn}" if ns else cn
            scripts[obj.path_id] = f"{tt.get('m_AssemblyName')}::{full}"
        elif obj.type.name == "BuildSettings":
            tt = obj.read_typetree(check_read=False)
            print("Scenes in BuildSettings:", tt.get("scenes"))

    targets = [
        "resources.assets",
        "level0", "level1", "level2", "level3", "level4",
        "sharedassets0.assets", "sharedassets1.assets",
        "sharedassets2.assets", "sharedassets3.assets", "sharedassets4.assets",
    ]

    for fname in targets:
        env = UnityPy.load(str(DATA_DIR / fname))
        print(f"\n=== {fname} ===")
        cls_counts = Counter()
        interesting = []
        for obj in env.objects:
            if obj.type.name == "Font":
                tt = obj.read_typetree(check_read=False)
                print(f"  [Font] path_id={obj.path_id} name={tt.get('m_Name')!r}")
            elif obj.type.name == "TextAsset":
                tt = obj.read_typetree(check_read=False)
                print(f"  [TextAsset] path_id={obj.path_id} name={tt.get('m_Name')!r} len={len(str(tt.get('m_Script', '')))}")
            elif obj.type.name == "MonoBehaviour":
                tt = obj.read_typetree(check_read=False)
                sp = tt.get("m_Script", {})
                pid = sp.get("m_PathID", 0)
                cls = scripts.get(pid, f"script_pid={pid}")
                cls_counts[cls] += 1
                mname = tt.get("m_Name", "")
                raw_len = len(obj.get_raw_data())
                if mname or "I2.Loc" in cls or "TMPro" in cls or "SO" in cls or "Settings" in cls or "Lang" in cls:
                    interesting.append((obj.path_id, raw_len, mname, cls))
        for cls, cnt in cls_counts.most_common():
            print(f"  count={cnt:4d} | {cls}")
        if fname in ("resources.assets", "sharedassets0.assets") or len(interesting) <= 30:
            for pid, rlen, mname, cls in interesting:
                print(f"    -> pid={pid:5d} len={rlen:8d} name={mname!r:35s} cls={cls}")
        else:
            named = [x for x in interesting if x[2]]
            print(f"  Named MonoBehaviours ({len(named)}):")
            for pid, rlen, mname, cls in named[:40]:
                print(f"    -> pid={pid:5d} len={rlen:8d} name={mname!r:35s} cls={cls}")

if __name__ == "__main__":
    main()
