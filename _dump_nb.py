import json

p = r"c:\Users\Ignacio\Documents\icloud2\AAUdem\Ene-May 2026\IA 2\ProyFinal\YOLO11m_Soccer_Detection.ipynb"
with open(p, encoding="utf-8") as f:
    nb = json.load(f)
out = []
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "code":
        continue
    s = "".join(c["source"])
    if "#" in s or '"""' in s:
        out.append(f"===CELL {i}===\n{s}\n")
path_write = p.replace(".ipynb", "_code_dump.txt")
with open(path_write, "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print("wrote", path_write)
