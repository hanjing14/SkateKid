# Rebuilds "Skate Motion Test4.html" from page_template.html by embedding images.
import base64, json, pathlib, sys
here = pathlib.Path(__file__).parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else here.parent / "Skate Motion Test4.html"
b64 = lambda f: "data:image/webp;base64," + base64.b64encode((here / f).read_bytes()).decode()
A = {"hero": b64("wheel_blue_web.webp"), "skates": {}}
for k in ["blue", "pink", "mint"]:
    A["skates"][k] = {"body": b64(f"skate_{k}_body_web.webp"), "wheel": b64(f"wheel_{k}_web.webp"),
                      "L": json.loads((here / f"layout_{k}.json").read_text())}
frames = sorted((here / "frames").glob("g*.webp"))
A["kid"] = {"frames": [b64("frames/" + f.name) for f in frames], "slalom": [b64("frames2/" + f.name) for f in sorted((here / "frames2").glob("s*.webp"))], "helmet": {**json.loads((here / "helmet.json").read_text()), "color": "#F4B5CA"}}
A["kids"] = [b64("kids/" + f.name) for f in sorted((here / "kids").glob("kid*.webp"))]
t = (here / "page_template.html").read_text().replace("__ASSETS__", json.dumps(A))
out.write_text(t); print("wrote", out, len(t))
