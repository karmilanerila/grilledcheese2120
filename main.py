import os

ENTRY = (
    "Assemble 15mm potato bread, 45g grated fontina + 30g sharp cheddar "
    "edge-to-edge, 5g butter a side; freeze 15 minutes, grill from a cold "
    "pan on low 4 minutes a side—crust shatters, cheese stays put."
)


def main() -> None:
    assert len(ENTRY) == 197
    assert "\n" not in ENTRY and ENTRY.endswith("stays put.")
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
