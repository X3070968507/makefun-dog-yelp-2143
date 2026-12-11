import os

LINE = '4 stars: He calls 6 a.m. too early for my breakfast, then drops toast crumbs in my bowl like garnish; still, he pre-warms my sofa dent and apologizes to my paw, so I renew the lease nightly.'


def main() -> None:
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
