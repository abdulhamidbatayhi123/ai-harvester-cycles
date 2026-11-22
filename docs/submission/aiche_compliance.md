# AIChE Journal compliance table (Paper 4)

Rules read live on 2026-11-11/12 (section 1a of ~/.claude/PAPER_WORKFLOW_LESSONS.md). Re-check every row right before
submission. Sources:
[G] author guidelines, https://aiche.onlinelibrary.wiley.com/hub/journal/15475905/homepage/forauthors.html (read 2026-11-11)
[P] Manuscript Content - Pointers for Authors (PDF linked from [G]; read 2026-11-12)
[U] AIChE Journal SI units (PDF linked from [G]; downloaded 2026-11-12)
[D] Wiley data sharing policy, https://authors.wiley.com/author-resources/Journal-Authors/open-access/data-sharing-citation/data-sharing-policy.html (read 2026-11-12)
[A] Wiley publishing ethics, AI section, https://authors.wiley.com/ethics-guidelines/index.html (read 2026-11-12)
[B] Editorial board, https://aiche.onlinelibrary.wiley.com/hub/journal/15475905/homepage/editorialboard.html (read 2026-11-12)
[E] Editorial "New data sharing requirements for AIChE Journal authors" (Sholl 2023, doi:10.1002/aic.18017); text supplied
    by the author on 2026-11-12 (the Wiley reader does not render for automated browsers). Manuscripts missing either
    element below are rejected without review.

| Rule | Source | What the package does | Status |
|---|---|---|---|
| Fits a topical area; Separations excludes "purely modeling exercises ... with no attempt to compare to experimental data or to benchmark" | [P] | Separations: Materials, Devices and Processes; every test is on measured DVS data and benchmarks against the published model | PASS |
| Rigor, novelty, innovation | [G] | rigor: frozen protocol, harnesses, two dry-mass rules; novelty framed as a validated negative answer to a screening question (cover letter) | PASS (risk noted) |
| Title fewer than 120 letters and spaces | [G] | 117 characters | PASS |
| Abstract at most 150 words, states objective and conclusions | [G] | 142 words (build gate fails above 147) | PASS |
| Topical heading and five key words | [G] | after the abstract | PASS |
| 12 pt, double spaced, 1 inch margins; below 35 pages with figures inline | [G] | main.tex layout; 34 pages, one below the limit (build gate G5b fails at 35); new material goes to the SI unless pages are freed | PASS |
| SI units for dimensional quantities | [G],[U] | min, mg and degrees C are accepted for use with SI; wt% and % RH dimensionless | PASS (check [U] list at submission) |
| Notation section only if symbols are not all defined in the text | [G] | every symbol defined where introduced (Methods, Eq. 1-2) | PASS |
| Plain Language Summary, at most 250 characters | [G] | 204 characters, docs/submission/aiche_metadata.md | PASS |
| Graphical abstract fitting 50 mm x 60 mm, legible | [G] | figures/out/fig_toc.* (50 x 60 mm, fonts >= 6 pt) | PASS |
| References numbered in citation order, AMA style, all authors; "complete information" incl. titles of periodicals (the guidelines' AMA example spells out "AIChE Journal") | [G] | make_refs_master.py STYLE = "ama" with full journal names; build checks order of first citation | PASS |
| Appendices in Supplementary Material | [G] | SI Notes 1-4 | PASS |
| Figures TIFF or EPS; color free | [G] | paper/tex/package_aiche.py writes every figure as 600 dpi TIFF (plus the vector PDF) into dist/aiche/ | PASS |
| LaTeX: no directory structure for external files; PDF of the manuscript for review | [G] | package_aiche.py flattens every \includegraphics path and test-compiles the flat folder; main.pdf and si.pdf included | PASS |
| Cover letter: short statement, readership, originality | [G] | private/cover_letter_aichej.md (kept out of git) | PASS |
| 4-6 suggested reviewers, >= 2 with AIChE J papers in 10 years, justified, no colleagues | [G],[B] | private/suggested_reviewers.md: 3 with AIChE J papers, none on the board | PASS |
| CRediT roles for authors | [G] | Author Contributions section (A.B. all research and writing roles; H.C., the supervisor and corresponding author since 2026-11-23, supervision; both read and approved the final manuscript) | PASS |
| Data Availability Statement with link and persistent identifier; scripts archived | [D] | GitHub + Zenodo 10.5281/zenodo.24448988 (v1.0.4, the submitted files with the two-author byline; earlier versions 24275720 = v1.0.3, 24260908 = v1.0.2, 24243541 = v1.0.1 and 24148229 = v1.0.0, all in concept 10.5281/zenodo.24148228) | PASS |
| Shared data cited in the reference list | [D] | own archive cited (Batayhi2026Archive, version 1.0.4, DOI reserved 2026-11-23 and metadata read from the Zenodo draft before the tag; published 2026-11-23 (md5 d1e0dd876cbba66020f49c50405f7cda verified, = git archive of tag v1.0.4) and re-read from DataCite the same day, reference unchanged; v1.0.3 published 2026-11-16 (md5 554f2f5272c7cccb636fc46349d63c68 verified) and re-read from DataCite the same day; as for v1.0.2: metadata read from DataCite after publication, 2026-11-15: creator, title, year, version and license as registered) | PASS |
| AI disclosure: tool, purpose, whether it influenced key arguments or conclusions, how outputs were verified | [A] | author's wording plus model names and a verification sentence (author's choice 2026-11-12), in the Acknowledgments as in recent AIChE J papers | PASS |
| Supplementary Material shares the numerical data of every figure with data (including SI figures); a primary file lists the contents and format of any other files | [E] | figure scripts write <figure>.data.csv from the plotted artists; package builds figure_data.zip with README; Supporting Note S5 lists the files; build gate G6 refuses a data figure without its file | PASS |
| A section titled "Data Availability and Reproducibility Statement" before the Conclusion: which figure data are in the SI, and the steps taken for reliability and reproducibility (calibration, reproduction of earlier work, uncertainty estimation) | [E] | Section before the Conclusions: figure data; freeze; synthetic harnesses with known truth; in-sample reproduction of the published model; independent re-implementation of the decision rule (240/240); noise floor and exact cluster tests; two dry-mass rules; exact recomputation; build-checked numbers | PASS |
| American spelling (US journal) | style | converted (incl. aluminum, license); British forms in the banned list (build gate G4) | PASS |
| Wiley/AIChE name the SI "Supporting Information"; recent papers write "Figure" | [G], 1a.3 | renamed throughout (Supporting Note/Table/Figure; Figure~n); SI on letter paper like the main text | PASS |
| Structure and style of recent AIChE J papers of this type (8 open-access 2023-2026 papers read: 10.1002/aic.18779, 70045, 18600, 18627, 70604, 18573, 70404, 18074) | 1a.3 | numbered sections; Methods before Results; Results, Discussion, Conclusions; no Notation section; back matter Author Contributions, Acknowledgments (AI note), Conflict of Interest, Data Availability, Supporting Information; abstract about 150 words; negative results stated directly | PASS |
| Optional "under review" preprint at submission (Authorea) | [G] | author chose YES (2026-11-12): opt in on the submission form | PASS (at submission) |
