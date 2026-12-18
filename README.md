# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun · u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/Mitselwixel/kitchen-perfumery-black-opium/rank.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/Mitselwixel/kitchen-perfumery-black-opium/reward.svg)](https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

Bounty: https://make.fun/bounty/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135

Entry for the make.fun bounty "Kitchen Perfumery: An Inspired-By Black
Opium Recipe". Running `main.py` (Python 3, standard library only)
writes one beginner DIY perfume recipe, at most 1000 characters, to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set).

## Recipe design

The recipe covers all eight publicly known Black Opium notes with real
fragrance materials and no invented notes:

- **Black coffee** — coffee absolute, pre-diluted to 10% in alcohol
- **Vanilla** — vanillin crystals, dissolved in a lukewarm water bath
- **Jasmine** — jasmine absolute at 10%
- **Orange blossom** — orange blossom absolute at 10%
- **Pear** — pear ester (ethyl 2,4-decadienoate) at 10%, a small
  top-note sparkle
- **Pink pepper** — pink pepper essential oil at 10%
- **Patchouli** — patchouli essential oil, neat
- **Cedar** — Atlas cedarwood essential oil, neat

Potent absolutes and the pear ester are used as 10% dilutions so every
amount is at least 0.4 g and can be weighed on an ordinary 0.1 g
kitchen scale, and so a beginner is not handling large amounts of
concentrated absolutes.

## Gram arithmetic

| Ingredient | Grams |
| --- | ---: |
| Vanillin | 1.2 |
| Coffee absolute 10% | 2.0 |
| Jasmine absolute 10% | 1.5 |
| Orange blossom absolute 10% | 1.2 |
| Pear ester 10% | 0.4 |
| Pink pepper oil 10% | 0.6 |
| Patchouli oil | 0.4 |
| Cedarwood Atlas oil | 0.6 |
| **Fragrance materials subtotal** | **7.9** |
| Perfumer's alcohol / 190-proof ethanol | 22.1 |
| **Total** | **30.0** |

Neat aromatics total about 2.77 g (1.2 vanillin + 0.20 coffee + 0.15
jasmine + 0.12 orange blossom + 0.04 pear ester + 0.06 pink pepper +
0.4 patchouli + 0.6 cedarwood), so the finished perfume is roughly 9%
strength and about 35 ml by volume — a plausible small spray bottle.

## Safety and process

The entry text itself carries the beginner safeguards: flammable
alcohol kept from flame, eyes and children; no direct heat, only a
lukewarm water bath to dissolve the vanillin; three weeks of dark,
cool maceration with gentle daily shaking in week one, then one more
week of rest; optional coffee-filtering only if cloudy; a 48-hour
inner-elbow patch test; no use on broken skin or in pregnancy; stop
if itching or redness appears; and a pointer to each supplier's
safety/IFRA guidance. It is an inspired-by recipe, not a dupe or exact
copy of the commercial fragrance.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
