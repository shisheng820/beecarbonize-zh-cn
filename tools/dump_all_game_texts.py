import json
import os
import pathlib
import struct
import UnityPy
from UnityPy.helpers.TypeTreeGenerator import TypeTreeGenerator
from UnityPy.helpers import TypeTreeHelper

TypeTreeHelper.read_typetree_boost = False

GAME_DIR = pathlib.Path(os.environ["BEECARBONIZE_DIR"])
DATA_DIR = GAME_DIR / "Beecarbonize_Data"
OUT_DIR = pathlib.Path(__file__).resolve().parents[1] / "extracted"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def parse_i2_languages_binary(raw: bytes) -> dict:
    pos = 0

    def align4():
        nonlocal pos
        if pos % 4:
            pos += 4 - (pos % 4)

    def r_int():
        nonlocal pos
        v = struct.unpack_from("<i", raw, pos)[0]
        pos += 4
        return v

    def r_i64():
        nonlocal pos
        v = struct.unpack_from("<q", raw, pos)[0]
        pos += 8
        return v

    def r_f32():
        nonlocal pos
        v = struct.unpack_from("<f", raw, pos)[0]
        pos += 4
        return v

    def r_bool_aligned():
        nonlocal pos
        v = raw[pos] != 0
        pos += 1
        align4()
        return v

    def r_u8_aligned():
        nonlocal pos
        v = raw[pos]
        pos += 1
        align4()
        return v

    def r_str():
        nonlocal pos
        n = r_int()
        s = raw[pos : pos + n].decode("utf-8")
        pos += n
        align4()
        return s

    def r_bytes():
        nonlocal pos
        n = r_int()
        b = list(raw[pos : pos + n])
        pos += n
        align4()
        return b

    go_file, go_path = r_int(), r_i64()
    enabled = r_u8_aligned()
    sc_file, sc_path = r_int(), r_i64()
    name = r_str()

    b1 = r_bool_aligned()
    b2 = r_bool_aligned()
    b3 = r_bool_aligned()

    nterms = r_int()
    terms = []
    for _ in range(nterms):
        term = r_str()
        ttype = r_int()
        nlangs = r_int()
        langs = [r_str() for _ in range(nlangs)]
        flags = r_bytes()
        ntouch = r_int()
        touch = [r_str() for _ in range(ntouch)]
        terms.append({
            "Term": term,
            "TermType": ttype,
            "Languages": langs,
            "Flags": flags,
            "Languages_Touch": touch,
        })

    case_insensitive = r_bool_aligned()
    on_missing = r_int()
    app_name = r_str()

    nlangs_meta = r_int()
    languages = []
    for _ in range(nlangs_meta):
        lname = r_str()
        lcode = r_str()
        lflags = r_u8_aligned()
        languages.append({"Name": lname, "Code": lcode, "Flags": lflags})

    ignore_device = r_bool_aligned()
    allow_unload = r_int()
    web_url = r_str()
    sheet_key = r_str()
    sheet_name = r_str()
    last_ver = r_str()
    up_freq = r_int()
    ed_freq = r_int()
    up_sync = r_int()
    up_delay = r_f32()
    nassets = r_int()
    assets = [{"m_FileID": r_int(), "m_PathID": r_i64()} for _ in range(nassets)]

    assert pos == len(raw), f"Expected EOF {len(raw)}, got {pos}"
    return {
        "m_GameObject": {"m_FileID": go_file, "m_PathID": go_path},
        "m_Enabled": enabled,
        "m_Script": {"m_FileID": sc_file, "m_PathID": sc_path},
        "m_Name": name,
        "mSource": {
            "UserAgreesToHaveItOnTheScene": b1,
            "UserAgreesToHaveItInsideThePluginsFolder": b2,
            "GoogleLiveSyncIsUptoDate": b3,
            "mTerms": terms,
            "CaseInsensitiveTerms": case_insensitive,
            "OnMissingTranslation": on_missing,
            "mTerm_AppName": app_name,
            "mLanguages": languages,
            "IgnoreDeviceLanguage": ignore_device,
            "_AllowUnloadingLanguages": allow_unload,
            "Google_WebServiceURL": web_url,
            "Google_SpreadsheetKey": sheet_key,
            "Google_SpreadsheetName": sheet_name,
            "Google_LastUpdatedVersion": last_ver,
            "GoogleUpdateFrequency": up_freq,
            "GoogleInEditorCheckFrequency": ed_freq,
            "GoogleUpdateSynchronization": up_sync,
            "GoogleUpdateDelay": up_delay,
            "Assets": assets,
        },
    }


def main():
    gen = TypeTreeGenerator("6000.0.59f2")
    gen.load_local_game(str(GAME_DIR))

    def fix_byte_array_align(node):
        if node.m_Type == "Array" and len(node.m_Children) == 2 and node.m_Children[1].m_Type in ("UInt8", "SInt8", "char"):
            node.m_Children[1].m_MetaFlag = node.m_Children[1].m_MetaFlag & ~0x4000
        for ch in node.m_Children:
            fix_byte_array_align(ch)
        return node

    node_cache = {}
    def get_cls_nodes(asm_name, cls_name):
        key = (asm_name, cls_name)
        if key not in node_cache:
            asm_dll = asm_name if asm_name.endswith(".dll") else asm_name + ".dll"
            node_cache[key] = fix_byte_array_align(gen.get_nodes_up(asm_dll, cls_name))
        return node_cache[key]

    ggm = UnityPy.load(str(DATA_DIR / "globalgamemanagers"), str(DATA_DIR / "globalgamemanagers.assets"))
    scripts = {}
    for obj in ggm.objects:
        if obj.type.name == "MonoScript":
            tt = obj.read_typetree(check_read=False)
            ns = tt.get("m_Namespace", "")
            cn = tt.get("m_ClassName", "")
            full = f"{ns}.{cn}" if ns else cn
            scripts[obj.path_id] = (tt.get("m_AssemblyName", ""), full)

    # 1. Inspect resources.assets
    env_res = UnityPy.load(str(DATA_DIR / "resources.assets"))
    i2_data = None
    tmp_info = []
    resource_cards = []

    for obj in env_res.objects:
        if obj.type.name != "MonoBehaviour":
            continue
        hdr = obj.read_typetree(check_read=False)
        pid = hdr.get("m_Script", {}).get("m_PathID", 0)
        asm_name, cls_name = scripts.get(pid, ("", ""))
        if cls_name == "I2.Loc.LanguageSourceAsset":
            i2_data = parse_i2_languages_binary(bytes(obj.get_raw_data()))
            src = i2_data["mSource"]
            print("=== I2Languages ===")
            for idx, lang in enumerate(src["mLanguages"]):
                print(f"  Lang[{idx}]: Name={lang['Name']!r} Code={lang['Code']!r} Flags={lang['Flags']}")
            print(f"  Total mTerms: {len(src['mTerms'])}")
            print(f"  GoogleUpdateFrequency: {src['GoogleUpdateFrequency']}")
        elif cls_name in ("TMPro.TMP_FontAsset", "TMPro.TMP_Settings", "TMPro.TMP_SpriteAsset"):
            tt = obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name))
            tmp_info.append({
                "file": "resources.assets",
                "path_id": obj.path_id,
                "class": cls_name,
                "name": tt.get("m_Name"),
                "keys": list(tt.keys()),
                "data": {k: v for k, v in tt.items() if k in ("m_Name", "m_Version", "m_AtlasWidth", "m_AtlasHeight", "m_AtlasPopulationMode", "m_FallbackFontAssetTable", "m_defaultFontAsset", "m_fallbackFontAssets", "m_warningsDisabled", "m_FontInfo", "m_FaceInfo", "m_FontWeightTable", "normalStyle", "normalSpacingOffset", "boldStyle", "boldSpacing")},
            })
        elif cls_name == "ResourceCardSO":
            tt = obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name))
            resource_cards.append(tt)

    (OUT_DIR / "i2_languages_raw.json").write_text(json.dumps(i2_data, ensure_ascii=False, indent=2), encoding="utf-8")

    # 2. Inspect sharedassets0.assets & sharedassets1.assets
    for sname in ("sharedassets0.assets", "sharedassets1.assets"):
        env_s = UnityPy.load(str(DATA_DIR / sname))
        cards = []
        events = []
        sectors = []
        card_mgr = None
        for obj in env_s.objects:
            if obj.type.name != "MonoBehaviour":
                continue
            hdr = obj.read_typetree(check_read=False)
            pid = hdr.get("m_Script", {}).get("m_PathID", 0)
            asm_name, cls_name = scripts.get(pid, ("", ""))
            if cls_name == "TMPro.TMP_FontAsset":
                tt = obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name))
                tmp_info.append({
                    "file": sname,
                    "path_id": obj.path_id,
                    "class": cls_name,
                    "name": tt.get("m_Name"),
                    "keys": list(tt.keys()),
                    "data": {k: v for k, v in tt.items() if k in ("m_Name", "m_Version", "m_AtlasWidth", "m_AtlasHeight", "m_AtlasPopulationMode", "m_FallbackFontAssetTable", "m_FaceInfo", "m_FontWeightTable", "normalStyle", "normalSpacingOffset", "boldStyle", "boldSpacing", "m_AtlasRenderMode", "m_SamplingPointSize", "m_AtlasPadding")},
                })
            elif cls_name == "UpgradeCardSO":
                cards.append(obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name)))
            elif cls_name == "EventCardSO":
                events.append(obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name)))
            elif cls_name == "SectorCardSO":
                sectors.append(obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name)))
            elif cls_name == "CardDataManagerSO":
                card_mgr = obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name))
        if sname == "sharedassets1.assets":
            print(f"\n=== sharedassets1.assets SOs: UpgradeCards={len(cards)}, EventCards={len(events)}, Sectors={len(sectors)} ===")
            (OUT_DIR / "game_cards_so.json").write_text(
                json.dumps({"card_manager": card_mgr, "upgrade_cards": cards, "event_cards": events, "sector_cards": sectors, "resource_cards": resource_cards}, ensure_ascii=False, indent=2),
                encoding="utf-8",
            )

    (OUT_DIR / "tmp_font_info.json").write_text(json.dumps(tmp_info, ensure_ascii=False, indent=2), encoding="utf-8")

    # 3. Inspect all scenes (level0..level4) + sharedassets1 prefabs
    scene_names = {
        "level0": "MainMenu",
        "level1": "Cards",
        "level2": "Encyclopedia",
        "level3": "GameEnd",
        "level4": "Help",
        "sharedassets1.assets": "Prefabs_sharedassets1",
    }
    scene_report = {}
    for fname, sname in scene_names.items():
        env_l = UnityPy.load(str(DATA_DIR / fname))

        go_names = {}
        parent_map = {}
        go_to_tf = {}

        for obj in env_l.objects:
            if obj.type.name == "GameObject":
                tt = obj.read_typetree()
                go_names[obj.path_id] = tt.get("m_Name", "")
            elif obj.type.name in ("Transform", "RectTransform"):
                tt = obj.read_typetree()
                go_pid = tt.get("m_GameObject", {}).get("m_PathID", 0)
                par_pid = tt.get("m_Father", {}).get("m_PathID", 0)
                parent_map[obj.path_id] = (go_pid, par_pid)
                go_to_tf[go_pid] = obj.path_id

        def get_go_path(go_pid):
            parts = []
            tf = go_to_tf.get(go_pid, 0)
            visited = set()
            while tf and tf not in visited:
                visited.add(tf)
                g, par = parent_map.get(tf, (0, 0))
                parts.append(go_names.get(g, f"GO_{g}"))
                tf = par
            if not parts and go_pid in go_names:
                parts.append(go_names[go_pid])
            return "/".join(reversed(parts))

        localizes = {}
        tut_texts = {}
        lang_btns = []
        texts = []
        other_loc_sources = []

        for obj in env_l.objects:
            if obj.type.name != "MonoBehaviour":
                continue
            hdr = obj.read_typetree(check_read=False)
            pid = hdr.get("m_Script", {}).get("m_PathID", 0)
            asm_name, cls_name = scripts.get(pid, ("", ""))
            go_pid = hdr.get("m_GameObject", {}).get("m_PathID", 0)

            if cls_name == "I2.Loc.Localize":
                tt = obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name))
                localizes[go_pid] = {
                    "path_id": obj.path_id,
                    "go_path": get_go_path(go_pid),
                    "mTerm": tt.get("mTerm", ""),
                    "mTermSecondary": tt.get("mTermSecondary", ""),
                    "FinalTerm": tt.get("FinalTerm", ""),
                }
            elif cls_name == "I2.Loc.LanguageSource":
                other_loc_sources.append({"path_id": obj.path_id, "go_path": get_go_path(go_pid)})
            elif cls_name == "TutorialText":
                tt = obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name))
                tut_texts[go_pid] = {"path_id": obj.path_id, "go_path": get_go_path(go_pid), "data": {k: v for k, v in tt.items() if not k.startswith("m_")}}
            elif cls_name == "LangButton":
                tt = obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name))
                lang_btns.append({"path_id": obj.path_id, "go_pid": go_pid, "go_path": get_go_path(go_pid), "LangCode": tt.get("LangCode")})
            elif cls_name in ("TMPro.TextMeshPro", "TMPro.TextMeshProUGUI", "UnityEngine.UI.Text"):
                tt = obj.read_typetree(nodes=get_cls_nodes(asm_name, cls_name))
                txt = tt.get("m_text", tt.get("m_Text", ""))
                font_ref = tt.get("m_fontAsset", tt.get("m_FontData", {}).get("m_Font", {}))
                texts.append({
                    "path_id": obj.path_id,
                    "go_pid": go_pid,
                    "go_path": get_go_path(go_pid),
                    "class": cls_name,
                    "text": txt,
                    "font_ref": font_ref,
                    "font_size": tt.get("m_fontSize", ""),
                    "auto_size": tt.get("m_enableAutoSizing", ""),
                    "overflow": tt.get("m_overflowMode", ""),
                })

        for t in texts:
            t["localize"] = localizes.get(t["go_pid"])
            t["tutorial_text"] = tut_texts.get(t["go_pid"])

        unlocalized = [t for t in texts if not t["localize"] and not t["tutorial_text"] and str(t["text"]).strip()]
        print(f"\n=== {fname} ({sname}) ===")
        print(f"  Texts={len(texts)}, Localizes={len(localizes)}, TutorialTexts={len(tut_texts)}, LangButtons={len(lang_btns)}, ExtraSources={len(other_loc_sources)}")
        if lang_btns:
            print(f"  LangButtons: {lang_btns}")
        print(f"  Unlocalized non-empty texts ({len(unlocalized)}):")
        for u in unlocalized:
            print(f"    [{u['class'].split('.')[-1]}] {u['go_path']} => {u['text']!r}")

        scene_report[fname] = {
            "scene_name": sname,
            "lang_buttons": lang_btns,
            "other_loc_sources": other_loc_sources,
            "localizes": list(localizes.values()),
            "tutorial_texts": list(tut_texts.values()),
            "texts": texts,
        }

    (OUT_DIR / "scene_text_audit.json").write_text(json.dumps(scene_report, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
