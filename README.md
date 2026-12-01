# Midnight Honey-Butter Crunch Toast

[![make.fun · u-carbon-forge-the-midnight-toast-recipe-contest-561c0226](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![rank](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/rayarvan77/midnight-toast-recipe/rank.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)
[![reward](https://make.fun/badge/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226/rayarvan77/midnight-toast-recipe/reward.svg)](https://make.fun/bounty/u-carbon-forge-the-midnight-toast-recipe-contest-561c0226?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-the-midnight-toast-recipe-contest-561c0226)

An entry for [make.fun](https://make.fun)'s
`u-carbon-forge-the-midnight-toast-recipe-contest-561c0226` bounty: one
short toast recipe built on a single slice of bread and at most four
ordinary pantry ingredients, judged by AI on mouthwatering appeal,
inventiveness, and ease for a first-time cook.

## The recipe

> **Midnight Honey-Butter Crunch Toast**
>
> One thick slice of white bread, plus three pantry staples: salted
> butter, runny honey, ground cinnamon.
>
> Spread butter thick on one side. Lay it butter-side down in a hot,
> dry pan — no oil, no toaster. Two minutes, until the butter fries
> into a golden, crackling crust. Flip for 30 seconds to warm the
> other side.
>
> Slide it out, drizzle honey so it pools in the cracks and melts
> into the butter, then dust with cinnamon. Warm, runny honey; a
> bakery-at-2 a.m. smell.
>
> Eat it standing up, while the crust still crackles. Four minutes,
> one pan.

The recipe is 577 characters — inside the 600-character gate. The
twist is the technique, not an exotic ingredient: toasting
butter-side down in a dry pan fries the butter into a crisp,
caramelised crust instead of letting it just soak in. Everything
else is pantry-standard, and the whole thing takes four minutes with
one pan and no special equipment, so a first-time cook cannot really
get it wrong. Honey melting into the cracks and cinnamon smelling
like a bakery at 2 a.m. are the two sensory hooks that make you want
to make it right now, at midnight.

## The program

`main.py` (Python 3.13, standard library only) prints the recipe and
writes it to `/output/entry.txt`, after asserting it still starts
from one slice of bread, uses at most four pantry ingredients, and
stays within the 1–600 character gate:

```bash
python3 main.py
```

Output, verified locally (two runs, byte-identical):

```text
Midnight Honey-Butter Crunch Toast

One thick slice of white bread, plus three pantry staples: salted butter, runny honey, ground cinnamon.

Spread butter thick on one side. Lay it butter-side down in a hot, dry pan - no oil, no toaster. Two minutes, until the butter fries into a golden, crackling crust. Flip for 30 seconds to warm the other side.

Slide it out, drizzle honey so it pools in the cracks and melts into the butter, then dust with cinnamon. Warm, runny honey; a bakery-at-2 a.m. smell.

Eat it standing up, while the crust still crackles. Four minutes, one pan.
```

577 characters, 1 slice, 3 pantry ingredients, 4 minutes, 1 pan.
