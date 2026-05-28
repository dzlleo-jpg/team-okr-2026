# data/

This directory contains team OKR data files that are **not tracked by git** (excluded via `.gitignore`).

## Required files

| File | How to generate |
|------|----------------|
| `current-okr.json` | Run `python3 scripts/extract_okr.py data/your-excel.xlsx` |
| `current-okr.js` | Run: `printf 'var OKR_LOCAL_DATA = ' > data/current-okr.js && cat data/current-okr.json >> data/current-okr.js && printf ';\n' >> data/current-okr.js` |
| `*.xlsx` | Place your team OKR Excel file here |

## For first-time setup

1. Place your Excel file in this directory
2. Run the extract script to generate JSON
3. Generate the JS wrapper
4. The tracker offline mode and roadmap sync will then work correctly

## Privacy

These files contain real team work content and are excluded from the public repository.
They are deployed to Netlify directly from the local machine.
