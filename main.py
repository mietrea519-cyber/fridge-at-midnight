"""One Line: The Fridge at Midnight — make.fun bounty entry.

Writes a single sentence (1-280 characters, UTF-8) to /output/entry.txt.

Draft candidates considered against the judge's five criteria
(exact scene, surprise twist, clean setup+payoff, feels true,
avoids stock moves):
  a. At midnight I open the fridge like a detective returning to
     the scene, hoping the leftovers have changed their story.
  b. At midnight I opened the fridge, closed it, and opened it
     again, in case the food needed a second to get dressed.
  c. Opening the fridge at midnight, I found only two kinds of
     food: what I'm saving for someone, and what I'm lying about
     saving for someone.
  d. Opening the fridge at midnight, I realized the leftovers and
     I have the same plan: wait around until someone else deals
     with us.
"""

import os

# Final pick: candidate (c), polished for parallel structure. The
# twist ("lying about saving") is the laugh, the scene is exact,
# and it dodges the stock sad-light / snack-raid / diet-vow moves.
LINE = (
    "Opening the fridge at midnight, I found only two kinds of food: "
    "the kind I'm saving for someone, and the kind I'm lying about "
    "saving for someone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
