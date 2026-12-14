import os
import pathlib
import UnityPy

GAME_DIR = pathlib.Path(os.environ["BEECARBONIZE_DIR"])
DATA_DIR = GAME_DIR / "Beecarbonize_Data"
OUT_DIR = pathlib.Path(__file__).resolve().parents[1] / "extracted/font_refs"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    env = UnityPy.load(str(DATA_DIR / "sharedassets0.assets"), str(DATA_DIR / "resources.assets"))
    for obj in env.objects:
        if obj.type.name == "Texture2D":
            data = obj.read()
            if any(k in data.m_Name for k in ("Sassitude", "Inconsolata", "Liberation", "textsprites")):
                p = OUT_DIR / f"{data.m_Name}.png"
                # Composite white on dark background too for easy visual inspection of alpha-only SDF atlas
                img = data.image
                img.save(p)
                if img.mode == "RGBA" or img.mode == "A":
                    from PIL import Image
                    alpha = img.split()[-1]
                    vis = Image.merge("RGB", (alpha, alpha, alpha))
                    vis.save(OUT_DIR / f"{data.m_Name}_vis.png")
                print(f"Saved texture: {p.name} ({data.m_Width}x{data.m_Height}, mode={img.mode})")
        elif obj.type.name == "Material":
            tt = obj.read_typetree()
            mname = tt.get("m_Name", "")
            if any(k in mname for k in ("Sassitude", "Inconsolata", "Liberation")):
                props = tt.get("m_SavedProperties", {})
                floats = dict(props.get("m_Floats", []))
                colors = dict(props.get("m_Colors", []))
                print(f"Material: {mname}")
                print("  Floats:", {k: round(v, 4) for k, v in floats.items()})
                print("  Colors:", colors)
        elif obj.type.name == "TextAsset":
            tt = obj.read_typetree()
            if "LineBreaking" in tt.get("m_Name", ""):
                print(f"TextAsset {tt['m_Name']}: {tt.get('m_Script')!r}")


if __name__ == "__main__":
    main()
