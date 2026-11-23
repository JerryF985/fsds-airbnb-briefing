# FSDS Group Project: Airbnb Briefing for the Mayor

Group repository for the CASA Foundations of Spatial Data Science (FSDS) group assessment.

- Briefing task: <https://jreades.github.io/fsds/assessments/group.html>
- Reproducibility rubric: <https://jreades.github.io/fsds/assessments/code.html>
- AI policy (Category 2, assistive use only): <https://jreades.github.io/fsds/assessments/>

## Files

| File | Purpose |
|---|---|
| `Group_Work.qmd` | The submission. Python + Quarto, based on the official module template. |
| `bio.bib` | Bibliography. Add every source you cite here. |
| `harvard-cite-them-right.csl` | Citation style used by the template. |
| `AI_USE_LOG.md` | Running record of any AI tool use, needed for the declaration. |

## Rules from the rubric

1. **Write it in Python, in the `.qmd`.** Markers render `Group_Work.qmd` to PDF inside the `sds2026` container.
2. **It must run end to end in a fresh container.** Test this before every milestone.
3. **Download data from a URL inside the code.** Don't commit large data files. Use relative paths only.
4. **Before using any library that isn't in the container**, check for it with `try ... except ImportError` and only then `! pip install` it.
5. **For slow steps**, provide the processed data as a download and leave the original code in the file, commented out.
6. **Commit your own work under your own account.** Individual contributions are judged from the commit history. If one person commits everything, nobody's contribution can be seen.

## How we work

```bash
git clone https://github.com/JerryF985/fsds-airbnb-briefing.git
cd fsds-airbnb-briefing
git switch -c q1-yourname          # one branch per task
# ... edit Group_Work.qmd ...
git add Group_Work.qmd
git commit -m "Q1: listings funnel and borough map"
git push -u origin q1-yourname     # then open a pull request on GitHub
```

- Pull `main` before you start: `git switch main && git pull`.
- Keep pull requests small and edit only your own section, which keeps merge conflicts rare.
- Someone else reviews and merges each pull request.

Render locally (inside the container):

```bash
quarto render Group_Work.qmd --to pdf
```

## Tasks

| Section | Lead | Draft due | Status |
|---|---|---|---|
| 1. Is Airbnb 'out of control'? |  | Week 7 | not started |
| 2. How many professional landlords? |  | Week 8 | not started |
| 3. How many properties affected? |  | Week 9 | not started |
| 4. Pros and cons |  |  | not started |
| 5. Positive reframing |  |  | not started |
| Assumptions and limitations |  |  | not started |
| Final check: fresh-container render |  |  | not started |
