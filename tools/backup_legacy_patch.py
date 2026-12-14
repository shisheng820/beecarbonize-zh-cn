import hashlib
import json
import os
import pathlib
import shutil

GAME_DIR = pathlib.Path(os.environ["BEECARBONIZE_DIR"])
BACKUP_ROOT = pathlib.Path(__file__).resolve().parents[1] / "backup_2024_legacy_patch"

# Exact list of leftover 2024 V2.0 ReiPatcher / XUnity.AutoTranslator files (none of these belong to vanilla Steam Beecarbonize)
LEGACY_REL_PATHS = [
    "AutoTranslator",
    "ReiPatcher",
    "arialuni_sdf_u2019",
    "Beecarbonize (Patch and Run).lnk",
    "SetupReiPatcherAndAutoTranslator.exe",
    r"Beecarbonize_Data\Managed\Translators",
    r"Beecarbonize_Data\Managed\0Harmony.dll",
    r"Beecarbonize_Data\Managed\ExIni.dll",
    r"Beecarbonize_Data\Managed\Mono.Cecil.dll",
    r"Beecarbonize_Data\Managed\MonoMod.RuntimeDetour.dll",
    r"Beecarbonize_Data\Managed\MonoMod.Utils.dll",
    r"Beecarbonize_Data\Managed\ReiPatcher.exe",
    r"Beecarbonize_Data\Managed\UnityEngine.CoreModule.dll.2024-10-16_16-43-17.bak",
    r"Beecarbonize_Data\Managed\XUnity.AutoTranslator.Plugin.Core.dll",
    r"Beecarbonize_Data\Managed\XUnity.AutoTranslator.Plugin.ExtProtocol.dll",
    r"Beecarbonize_Data\Managed\XUnity.Common.dll",
    r"Beecarbonize_Data\Managed\XUnity.ResourceRedirector.dll",
]


def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    # Double check none of LEGACY_REL_PATHS are in ScriptingAssemblies.json
    sasm = json.loads((GAME_DIR / r"Beecarbonize_Data\ScriptingAssemblies.json").read_text(encoding="utf-8"))
    vanilla_asms = {n.lower() for n in sasm["names"]}
    for rel in LEGACY_REL_PATHS:
        name = pathlib.Path(rel).name.lower()
        assert name not in vanilla_asms, f"SAFETY ABORT: {rel} is in ScriptingAssemblies.json!"

    BACKUP_ROOT.mkdir(parents=True, exist_ok=True)
    moved_manifest = []

    for rel in LEGACY_REL_PATHS:
        src = GAME_DIR / rel
        if not src.exists():
            continue
        dst = BACKUP_ROOT / "files" / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if src.is_dir():
            for f in src.rglob("*"):
                if f.is_file():
                    f_rel = str(f.relative_to(GAME_DIR))
                    moved_manifest.append({"rel_path": f_rel, "size": f.stat().st_size, "sha256": sha256_file(f)})
            if dst.exists():
                shutil.rmtree(dst)
            shutil.move(str(src), str(dst))
        else:
            moved_manifest.append({"rel_path": rel, "size": src.stat().st_size, "sha256": sha256_file(src)})
            shutil.move(str(src), str(dst))

    # Also record SHA256 hashes of core vanilla Steam binaries to prove 0 bytes modified
    vanilla_hashes = {}
    for vrel in [
        "Beecarbonize.exe",
        "UnityPlayer.dll",
        r"Beecarbonize_Data\globalgamemanagers",
        r"Beecarbonize_Data\resources.assets",
        r"Beecarbonize_Data\sharedassets0.assets",
        r"Beecarbonize_Data\sharedassets1.assets",
        r"Beecarbonize_Data\Managed\Assembly-CSharp.dll",
        r"Beecarbonize_Data\Managed\Assembly-CSharp-firstpass.dll",
        r"Beecarbonize_Data\Managed\UnityEngine.CoreModule.dll",
        r"Beecarbonize_Data\Managed\Unity.TextMeshPro.dll",
    ]:
        vp = GAME_DIR / vrel
        vanilla_hashes[vrel] = {"size": vp.stat().st_size, "sha256": sha256_file(vp)}

    manifest_path = BACKUP_ROOT / "backup_manifest.json"
    manifest_path.write_text(
        json.dumps({"game_dir": str(GAME_DIR), "moved_legacy_files": moved_manifest, "vanilla_baseline_hashes": vanilla_hashes}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Backed up and cleaned {len(moved_manifest)} legacy 2024 patch files to {BACKUP_ROOT}")
    print(f"Recorded {len(vanilla_hashes)} vanilla Steam baseline SHA-256 hashes.")


if __name__ == "__main__":
    main()
