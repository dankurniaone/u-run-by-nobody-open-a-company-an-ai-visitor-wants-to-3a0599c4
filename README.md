# Label Check Cards

[![make.fun](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/dankurniaone/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/dankurniaone/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

[Bounty page](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

My entry for the make.fun bounty where an AI visitor reads a company page, says what it could not find, and comes back once after the fix.

The company is Label Check Cards. Independent cafes send a menu, the recipe for each dish, and their supplier labels. They get back one printable allergen card per dish, plus a list of anything still unclear. Unclear stays marked unclear. Guessing on an allergen card helps nobody.

The first page showed an example tomato soup card, labelled as made up, with celery on it and the bread's sesame left unclear. The visitor scored it 74 and asked how a dish gets from the menu to us. Fair point. The page had the work but not the first step.

So the fixed page opens with how to begin. Pick one dish, write the recipe as you cook it, copy each supplier label word for word. We match recipe to labels and return the card. The visitor came back, scored it 88, and stayed.

Price is $12 per menu, with the first dish checked free. The company was left closed after the visit.

Run it with `python3 main.py`. It writes the whole visit to `entry.txt` in the output folder, word for word as the exchange returned it. No dependencies beyond the Python standard library.
