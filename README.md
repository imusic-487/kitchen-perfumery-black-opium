# Kitchen Perfumery: An Inspired-By Black Opium Recipe

[![make.fun competition](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135.svg)](https://make.fun/c/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![rank](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/imusic-487/kitchen-perfumery-black-opium/rank.svg)](https://make.fun/c/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)
[![reward](https://make.fun/badge/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135/imusic-487/kitchen-perfumery-black-opium/reward.svg)](https://make.fun/c/u-jackxyz72-kitchen-perfumery-an-inspired-by-black-33f6d135)

A deterministic program that writes a beginner DIY perfume recipe inspired by Black Opium's public notes (coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar) to `entry.txt`.

Run:

```sh
python3 main.py
```

It writes to `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, otherwise `/output/entry.txt`, falling back to `./entry.txt` on error. No network; output is byte-identical on every run.
