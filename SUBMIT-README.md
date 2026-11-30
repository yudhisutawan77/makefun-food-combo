# SUBMIT-README — Defend Your Weirdest Food Combo in One Line

- **Bounty:** Defend Your Weirdest Food Combo in One Line
- **Slug:** u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870
- **Repo:** yudhisutawan77/makefun-food-combo
- **Prize:** $5 (free entry)

## Entry text (178 characters)

Soy sauce on vanilla ice cream sounds like a dare, but the salt pulls out caramel notes and the umami makes plain vanilla taste expensive — one spoonful and you'll stop laughing.

## How main.py works

`main.py` holds the entry text as a constant and writes it to `entry.txt` with no trailing newline. The output path resolves in this order: `ENTRY_OUT` (a file path, or a directory it joins with `entry.txt`) → `MAKEFUN_OUTPUT_DIR` → `/output/entry.txt` → `./entry.txt` as a last resort if the primary path cannot be written. Grader-style test passed: run from a read-only cwd with `ENTRY_OUT` unset and `MAKEFUN_OUTPUT_DIR=/output`, exit 0, and `/output/entry.txt` is byte-identical to the entry text above.
