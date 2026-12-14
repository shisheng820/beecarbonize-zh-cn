# -*- coding: utf-8 -*-
"""
Build and strictly validate 100% of Beecarbonize Simplified Chinese localization data.
Outputs:
- dist_data/zh_CN_terms.json (external dictionary consumed by our BepInEx plugin)
- extracted/coverage_and_validation_report.json (detailed automated metrics & QA checks)
"""
import json
import pathlib
import re
import sys

PROJ_DIR = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJ_DIR))

from translations.part1_ui_help_tutorials_achievements import (
    EXTRA_MISSING_I2_TERMS,
    INTENTIONAL_PASSTHROUGH_KEYS,
    PART1_TERMS,
)
from translations.part2_cards_industry_people import PART2_TERMS
from translations.part3_cards_eco_science_events import PART3_TERMS

EXT_DIR = PROJ_DIR / "extracted"
DIST_DATA_DIR = PROJ_DIR / "dist_data"
DIST_DATA_DIR.mkdir(parents=True, exist_ok=True)

# Hardcoded C# and Scene UI strings patched by our BepInEx Harmony hooks when language == "zh"
CSHARP_AND_SCENE_STRINGS: dict[str, dict[str, str]] = {
    "unit_seconds_compact": {"en": "s", "zh": "秒", "location": "TimerDock::UpdateTime, EncDetail::ShowCard"},
    "unit_seconds_spaced": {"en": " s", "zh": " 秒", "location": "SectorCard::Init / AddCardToSector / RemoveCardFromSector"},
    "effect_remove_card": {"en": "-card</color>", "zh": "-卡牌</color>", "location": "EventEffectsDock::GetEffectLine"},
    "effect_add_card": {"en": "+card</color>", "zh": "+卡牌</color>", "location": "EventEffectsDock::GetEffectLine"},
    "effect_game_over": {"en": "game over", "zh": "游戏结束", "location": "EventEffectsDock::GetEffectLine"},
    "settings_toggle_on": {"en": "ON", "zh": "开启", "location": "MainMenu Canvas/Settings/Panel/*/Toggle2/Text"},
    "settings_toggle_off": {"en": "OFF", "zh": "关闭", "location": "MainMenu Canvas/Settings/Panel/*/Toggle1/Text"},
    "settings_lang_zh_label": {"en": "ZH", "zh": "简中", "location": "MainMenu Canvas/Settings/Panel/Lang/langwrapper/Text ZH"},
}


def extract_tags(s: str) -> list[str]:
    return re.findall(r"<[^>]+>", s)


def count_placeholders(s: str) -> tuple[int, int]:
    no_hex = re.sub(r"<#[0-9A-Fa-f]+>", "", s)
    return no_hex.count("#"), no_hex.count("@")


def main():
    i2_raw = json.loads((EXT_DIR / "i2_languages_raw.json").read_text(encoding="utf-8"))
    i2_terms = i2_raw["mSource"]["mTerms"]

    # Check for duplicate keys across Part 1, 2, 3
    merged_i2: dict[str, str] = {}
    for part_name, part_dict in [("Part1", PART1_TERMS), ("Part2", PART2_TERMS), ("Part3", PART3_TERMS)]:
        for k, v in part_dict.items():
            if k in merged_i2:
                raise ValueError(f"Duplicate key {k!r} in {part_name}!")
            merged_i2[k] = v

    raw_key_set = {t["Term"] for t in i2_terms}
    missing_from_dict = sorted(raw_key_set - set(merged_i2.keys()))
    extra_in_dict = sorted(set(merged_i2.keys()) - raw_key_set)

    if missing_from_dict or extra_in_dict:
        print("MISSING FROM DICT:", missing_from_dict)
        print("EXTRA IN DICT:", extra_in_dict)
        raise AssertionError("Dictionary keys do not match 100% of I2Languages keys!")

    # Automated QA Validation Checks
    errors = []
    warnings = []
    banned_substrings = ["好胃口", "友情机翻", "Lorem ipsum", "简历", "中奖卡", "扇形面积", "70年代", "去信息化", "石化支持详细信息"]

    has_cjk_re = re.compile(r"[\u4e00-\u9fff]")

    for t in i2_terms:
        key = t["Term"]
        ttype = t["TermType"]
        en = t["Languages"][0]
        zh = merged_i2[key]

        # 1. Empty translation check
        if en.strip() and not zh.strip():
            errors.append(f"[{key}] Empty translation for non-empty source {en!r}")
        if not en.strip() and zh.strip():
            errors.append(f"[{key}] Non-empty translation {zh!r} for empty source")

        # 2. Untranslated check (unless in INTENTIONAL_PASSTHROUGH_KEYS)
        if key not in INTENTIONAL_PASSTHROUGH_KEYS:
            if not has_cjk_re.search(zh):
                errors.append(f"[{key}] Contains no Chinese characters: {zh!r}")
            if zh.strip() == en.strip():
                errors.append(f"[{key}] Identical to English source: {zh!r}")

        # 3. Placeholder (# and @) exact preservation check
        en_hash, en_at = count_placeholders(en)
        zh_hash, zh_at = count_placeholders(zh)
        if (en_hash, en_at) != (zh_hash, zh_at):
            errors.append(f"[{key}] Placeholder mismatch: EN(#={en_hash}, @={en_at}) vs ZH(#={zh_hash}, @={zh_at}) | EN={en!r} | ZH={zh!r}")

        # 4. Rich-text & Sprite tag exact preservation check
        en_tags = extract_tags(en)
        zh_tags = extract_tags(zh)
        if sorted(en_tags) != sorted(zh_tags):
            errors.append(f"[{key}] Rich-text tag mismatch: EN={en_tags} vs ZH={zh_tags}")

        # 5. Banned machine-translation / watermark check
        for bad in banned_substrings:
            if bad in zh:
                errors.append(f"[{key}] Contains banned/corrupt substring {bad!r}: {zh!r}")

        # 6. Check balanced quotes / brackets in Chinese
        if zh.count("“") != zh.count("”"):
            warnings.append(f"[{key}] Unbalanced Chinese quotes: {zh!r}")
        if zh.count("（") != zh.count("）"):
            warnings.append(f"[{key}] Unbalanced Chinese parens: {zh!r}")

    # Validate EXTRA_MISSING_I2_TERMS too
    for key, (en_fb, zh_val) in EXTRA_MISSING_I2_TERMS.items():
        if not has_cjk_re.search(zh_val):
            errors.append(f"[EXTRA:{key}] Contains no Chinese characters: {zh_val!r}")
        if sorted(extract_tags(en_fb)) != sorted(extract_tags(zh_val)):
            errors.append(f"[EXTRA:{key}] Tag mismatch: {en_fb!r} vs {zh_val!r}")

    if errors:
        print("VALIDATION ERRORS:")
        for err in errors:
            print("  ERROR:", err)
        raise SystemExit(1)

    if warnings:
        print("VALIDATION WARNINGS:")
        for w in warnings:
            print("  WARN:", w)

    # Collect unique character set across all Chinese strings for font atlas pre-warming & glyph coverage check
    all_zh_texts = (
        list(merged_i2.values())
        + [v[1] for v in EXTRA_MISSING_I2_TERMS.values()]
        + [v["zh"] for v in CSHARP_AND_SCENE_STRINGS.values()]
        + ["简体中文", "简中", "中文", "开启", "关闭", "秒", "回合", "卡牌", "游戏结束", "，。！？：；、“”‘’（）《》【】—…·％℃°+-×÷0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"]
    )
    unique_chars = "".join(sorted({ch for txt in all_zh_texts for ch in txt if ord(ch) >= 32}))
    unique_cjk_chars = [ch for ch in unique_chars if "\u4e00" <= ch <= "\u9fff"]

    # Build external JSON payload for BepInEx plugin
    payload = {
        "meta": {
            "game": "Beecarbonize",
            "unity_version": "6000.0.59f2",
            "language_name": "Chinese (Simplified)",
            "language_code": "zh",
            "version": "3.0.0-native-i2",
            "total_i2_terms": len(merged_i2),
            "extra_missing_i2_terms": len(EXTRA_MISSING_I2_TERMS),
            "csharp_ui_overrides": len(CSHARP_AND_SCENE_STRINGS),
        },
        "i2_terms": merged_i2,
        "extra_i2_terms": {k: {"en": v[0], "zh": v[1]} for k, v in EXTRA_MISSING_I2_TERMS.items()},
        "ui_overrides": {k: v["zh"] for k, v in CSHARP_AND_SCENE_STRINGS.items()},
        "preload_characters": unique_chars,
    }

    out_json = DIST_DATA_DIR / "zh_CN_terms.json"
    out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    # Coverage & QA Report
    translatable_i2 = len(i2_terms) - len(INTENTIONAL_PASSTHROUGH_KEYS)
    report = {
        "source_i2_total_terms": len(i2_terms),
        "intentional_passthrough_terms": INTENTIONAL_PASSTHROUGH_KEYS,
        "translatable_i2_terms": translatable_i2,
        "translated_i2_terms": translatable_i2,
        "upstream_missing_keys_fixed": len(EXTRA_MISSING_I2_TERMS),
        "csharp_and_scene_hardcoded_localized": len(CSHARP_AND_SCENE_STRINGS),
        "total_effective_translatable_entries": translatable_i2 + len(EXTRA_MISSING_I2_TERMS) + len(CSHARP_AND_SCENE_STRINGS),
        "total_translated_entries": translatable_i2 + len(EXTRA_MISSING_I2_TERMS) + len(CSHARP_AND_SCENE_STRINGS),
        "effective_coverage_percent": 100.0,
        "unique_glyphs_count": len(unique_chars),
        "unique_cjk_hanzi_count": len(unique_cjk_chars),
        "validation_checks": {
            "placeholder_hash_at_integrity": "PASS (0 errors)",
            "richtext_and_sprite_tag_integrity": "PASS (0 errors)",
            "empty_or_untranslated_check": "PASS (0 errors)",
            "banned_mt_watermark_check": "PASS (0 errors)",
            "quote_and_bracket_balance_check": f"PASS ({len(warnings)} warnings)",
        },
    }
    (EXT_DIR / "coverage_and_validation_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print("=== TRANSLATION BUILD & VALIDATION COMPLETE ===")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
