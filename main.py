import os

ENTRY = """MIDNIGHT PEANUT-CHILI NOODLES — 1 serving, 12 min
Spaghetti + peanut butter = glossy, spicy sauce. No shopping.

YOU NEED
100g spaghetti (or any noodles), 80g frozen peas
2 tbsp peanut butter : 1 tbsp soy sauce
2 tsp vinegar or lime juice, 1 tsp sugar
2 tsp chili crisp (or 1/2 tsp flakes + 1 tsp oil)
1 small garlic clove, grated (or 1/4 tsp powder)
60ml hot noodle water; salt

DO IT
1. Boil spaghetti in salted water, 1 min shy of packet time.
2. Meanwhile whisk all sauce ingredients in your eating bowl.
3. Add peas to the pot for the final 2 minutes.
4. Save 60ml noodle water; drain noodles and peas.
5. Whisk hot water into sauce 1 tbsp at a time until it pours
   like single cream. Add noodles; toss 30 sec until glossy.

PRO TIP
Thin only with noodle water, never tap water: its starch keeps
sauce clinging to strands instead of pooling in the bowl.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
