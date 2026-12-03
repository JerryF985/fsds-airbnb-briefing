# Krisztian Q1 — Python teaching package
Development only. Do not submit this ZIP. The original analysis.py and Q1_starter.qmd are retained unchanged; their authorship and correctness must be checked by the student. The added runner only calls existing functions. No new academic analysis or argument is supplied.

## Step-by-step (Windows / VS Code)
1. Extract the ZIP. Open the extracted folder in VS Code. Open Terminal > New Terminal.
2. Check Python: `python --version` (use `py` if needed). Select the intended interpreter in VS Code.
3. Optional local environment: `python -m venv .venv`. In PowerShell use `.venv\Scripts\Activate.ps1` or select the .venv interpreter. The course container is required for final testing.
4. Install local dependencies: `python -m pip install -r requirements.txt`. Jupyter is included only as a Quarto execution dependency; no notebook is needed.
5. Run `python run_analysis.py`. The runner prints stages and saves preview PNGs to outputs/. If it fails, read the traceback and fix the first error before proceeding. The code downloads data into data/; no source data is bundled.
6. Read analysis.py in this order: fetch, load, prepare, occupancy, borough_table, spatial, metrics, figure1–3. Use breakpoints or temporary print statements to inspect variables. Do not substitute expected numbers for actual results.
7. Verify the exact course listings URL (17 September 2026), housing ODS URL and borough GeoJSON URL. The latter was inferred in the original README. Verify columns, unique IDs, missing values and borough matches.
8. Review the original QMD. Make any student-approved fixes in both Python and QMD. All final figures/tables must be generated inside QMD, not imported from preview PNGs.
9. Check `quarto --version`; in the course container run `quarto render Q1_starter.qmd --to pdf` as a draft test. The original QMD needs bio.bib and has no supplied Harvard CSL. Resolve these with the lecturer/group so the final QMD runs alone; do not assume separate files will be available. Check extra libraries with try/except before installing them in QMD if necessary.
10. Merge Q1 into the group QMD, write your own briefing, read sources, cite them using BibTeX/Quarto, and test with only the final QMD in a fresh folder in sds2026. Commit your own work to GitHub. Submit only QMD and PDF, separately, through one group member.

## Validation targets from original README (not verified)
All listings 91,954; active 47,121; active entire homes 33,402. Above 90 nights: 70% review rate 5,806; 50% 8,399; 30% 13,544; Inside Airbnb estimate 12,709. Investigate discrepancies, never force results.

## Testing status
Python and QMD code syntax checked only. Downloads, real results, plots, course environment and PDF rendering not verified. Quarto not available in this runtime. The original QMD is a starter, not a compliant final submission.


## References fix
The QMD now uses `nocite: '@*'` and an explicit references block to test bibliography rendering. This lists the existing BibTeX entry even without an in-text citation. Before submission, remove nocite and cite only sources actually read, using Quarto citation keys. Verify the bibliography metadata and required Harvard CSL. Run `quarto render Q1_starter.qmd --to pdf` to regenerate the PDF. The included original PDF is historical and has not been updated.
