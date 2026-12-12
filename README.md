# dog-yelp-review-brian

[![make.fun Bounty](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![Rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/tsmile2410/dog-yelp-review-brian/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![Reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/tsmile2410/dog-yelp-review-brian/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A Python 3.13+ standard-library-only entry for the [make.fun bounty: Your Dog's One-Line Review of Living With You](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde).

## Architecture

- **`thinking_module.py`** — Holds the dry, deadpan floor-up dog persona, structured `ReviewDraft` candidates (exclamatory Yelp-style verdict, complaint/contrast, and what keeps the dog coming back), and strict `validate_review()` checks (single line, `<= 199` UTF-8 bytes/chars, no numeric/star-rating openers, no disallowed non-dog references).
- **`action_module.py`** — Handles CLI arguments (`--output` and `--interactive`), interactive candidate selection, and validated UTF-8 file output (defaulting to `/output/entry.txt`).
- **`main.py`** — Repository root entrypoint that prepends its own directory to `sys.path` before local imports so `python3 -P -s main.py` runs cleanly in isolated mode.

## Usage

Default non-interactive mode (writes to `/output/entry.txt`):

```bash
python3 -P -s main.py
```

Local test output:

```bash
python3 -P -s main.py --output ./entry.txt
```

Interactive candidate review and selection:

```bash
python3 -P -s main.py --interactive --output ./entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
