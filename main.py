import os
from pathlib import Path

CARD = "\n".join(
    [
        "CRISP GNOCCHI, LEMON BUTTER & PEAS (10 MIN, ONE PAN)",
        "00:41, Rani: 250g gnocchi, no sauce, peas in the freezer - skip the boiling pot.",
        "NEED: 250g shelf-stable gnocchi (frozen: step 2 lid = 3 1/2 min), 1 tbsp olive oil, 120g frozen peas",
        "20g butter, 1 grated garlic clove (or 1/2 tsp garlic powder), 1/2 tsp chilli flakes",
        "zest of 1/2 lemon + 2 tsp juice, 25g finely grated parmesan, 1/4 tsp salt, 1/4 tsp black pepper. Serves 1.",
        "1. Medium-high, oil shimmering in widest pan. Gnocchi one layer; leave 3 min till deep gold below.",
        "2. Stir, 2 min more. Peas + 3 tbsp water in, lid 90 sec: pillowy centres, no chalky core, bright peas.",
        "3. Lid off, 1-2 min, shake once, till the pan is dry and the edges re-crisp.",
        "4. Low: butter foams; garlic + chilli 30 sec, pale gold. Off heat add lemon, parmesan, salt, pepper; toss glossy.",
        "PRO TIP: lemon off heat keeps peas bright and parmesan glossy, not clumped in strings.",
    ]
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
