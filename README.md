# How did launch reliability change?

[Maven Return to Space](https://mavenanalytics.io/challenges/maven-return-to-space-challenge) · [Data mirror](https://github.com/vm8181/Space-Mission-Analysis)

The mirror contains 4,630 mission records from 4 October 1957 to 29 July 2022. The original Maven archive was unavailable for byte comparison.

All records enter the denominator, including prelaunch failures. Only 4,162 full successes enter the numerator. Missing prices do not remove missions.

SQLite groups launches by decade and operator. The operator table includes organizations with 100 or more missions to limit small-sample effects.

See [the chart](report.md), [decade totals](periods.csv) and [operators](scores.csv). The partial 2020s cannot be compared by raw volume with complete decades.

## Reproduce

Place the inputs listed in inputs.sha256 under `data/`. From the repository root, use Python 3.12 in a fresh virtual environment.

```sh
python -m pip install -r requirements.txt
shasum -a 256 -c inputs.sha256
OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 python train.py
python -m unittest
```

Only aggregate results are tracked.

Git author and committer dates were reconstructed retrospectively to reflect a 2025 study schedule.
