# 79 stroke teams assessed at least half of eligible patients early in each discipline

Prepared for Strolll by Rounak Das, 16 December 2026

In January to March 2026, 79 of 125 admitting teams met both the volume and timing screens. Salford Royal Hospital recorded 332 occupational therapy assessments and 334 physiotherapy assessments within 24 hours. Start with the teams that saw substantial numbers in both disciplines to ask about bedside rehabilitation.

## Data and checks

Pulled on 16 December 2026.

- [SSNAP · January to March 2026](https://new.strokeaudit.org/SSNAP0_Parent/file/51/JanMar2026-FullResultsPortfolio.xlsx)
- [Official file listing](https://ckan.publishing.service.gov.uk/dataset/sentinel-stroke-national-audit-programme-clinical-results-25-26/resource/35029855-ba52-429c-bdaa-be678156d333)

The Sentinel Stroke National Audit Programme reports teams that routinely admit patients on the H. Team centred 72h sheet. Compare occupational therapy (OT, H10.25–27) and physiotherapy (H11.25–27) assessments within 24 hours of the audit clock starting. Require at least 50 applicable patients and half assessed in each discipline. These thresholds select larger, active early assessment services.

Use the lower of the two assessment counts so a large volume in one discipline cannot dominate. Break ties by team name.

Separate discipline totals can include the same people. The lower count is not the number seen by both teams. The data do not identify bed-bound patients, trial eligibility, available staff time or willingness to run a study.

## Reproduce the analysis

Use Python 3.12 and curl. In a new virtual environment run the following commands in this directory.

```sh
python -m pip install openpyxl==3.1.5
python analyse.py
python render.py
```

The first command installs the spreadsheet reader used for workbook sources. The analysis downloads public data into a local .cache directory. Use a fresh directory to check for source revisions. It writes data.csv, analysis.json and quality-report.txt, including ten rows sampled with seed 161226. The second script builds index.html. Open it directly in a browser. Data are embedded in the page and search works locally.

The published text reflects the dated extract. Check the findings, order and suggested follow-up questions before using a later release. Original data rights remain with the respective publishers.
