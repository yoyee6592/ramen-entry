"""One-Line Recipe for the Perfect Bowl of Ramen.

Draft v1: Boil fresh ramen noodles until just springy, pour over rich
tonkotsu broth with chashu pork, a jammy egg, spring onions and nori,
then slurp loudly while it steams.
Review: assembled description, not a recipe; missing executable steps.
V2 (approved final, 180 chars): simmer time, tare, oil, noodle time,
toppings — a cookable one-line recipe.
"""

ENTRY = "Simmer pork bones, ginger and garlic 8 hours; season with soy-mirin tare and black garlic oil; cook noodles 90 seconds; top with chashu, ajitama egg, scallions and nori; slurp hot."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
