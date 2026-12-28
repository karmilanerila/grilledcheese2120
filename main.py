import os
ENTRY = ("Spread 4g mayo + 3g parmesan outside 15mm sourdough, pack edge-to-edge "
"40g fontina + 30g sharp cheddar; cold cast-iron, low 4 min/side, rack-rest 60s—crust like lace, center like lava.")
def main():
    assert len(ENTRY) == 184 and "\n" not in ENTRY
    out = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.txt"), "w", encoding="utf-8").write(ENTRY + "\n")
if __name__ == "__main__":
    main()
