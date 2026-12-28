ENTRY = (
    "Assemble 15mm potato bread, 45g grated fontina + 30g sharp cheddar "
    "edge-to-edge, 5g butter a side; freeze 15 minutes, grill from a cold "
    "pan on low 4 minutes a side—crust shatters, cheese stays put."
)


def main():
    assert len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
