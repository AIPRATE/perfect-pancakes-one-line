"""One-line recipe for perfect fluffy pancakes (199 characters).
Main-session re-check: ratio, leavening+acid, rest, heat, bubble cue, trick.
"""

LINE = (
    "Rest lumpy batter (1 cup flour, 3/4 cup buttermilk, 1 yolk, "
    "1 tsp baking powder, 1/4 tsp soda) 10 min, fold in stiff-whipped "
    "egg whites, cook medium-low till edge bubbles pop, flip once, never press."
)

if __name__ == "__main__":
    # The grader reads /output/entry.txt; also print for local checks.
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)
