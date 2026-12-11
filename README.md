# resume-matcher-ai

Resume to job matching project. Week 1: repository setup and seeded synthetic dataset.

## Setup (3 steps)

1. Install dependencies:
   ```
   python -m pip install -r requirements.txt
   ```
2. Generate the data:
   ```
   python src/matcher/data_gen.py
   ```
3. Run the tests:
   ```
   python -m pytest
   ```

## Sample output

```
{'candidates': 300, 'jobs': 60, 'outcomes': 1200}
```

Files are written to `data/synthetic/`. The same seed (42) always produces byte-identical files.

## Data notes

- Fixed start date (2026-01-01), timestamps span 6 months
- Messy skill strings: mixed casing, extra spaces, aliases such as Node.js and NodeJS
- About 25% fresh graduates with sparse profiles
- All data is synthetic, no real people