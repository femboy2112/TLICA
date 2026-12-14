# SMPTeX · GitHub Rendering Compatibility Ledger

[← README](README.md) · [Live test card](GITHUB_MATH_TEST_CARD.md) · [A/B probe](probes/OPERATORNAME_AB.md) · [Review checklist](RENDER_REVIEW_CHECKLIST.md)

## Calibrated layers

| Claim | Status | Evidence | Limit |
| --- | --- | --- | --- |
| GitHub documents `$...$`, `$`backtick delimiters, `$$...$$`, and fenced `math` | DOCUMENTED | [GitHub Math Docs](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions) | Documentation is not a specific live test |
| GitHub Markdown math uses MathJax | DOCUMENTED | GitHub Math Docs | Package/configuration details may vary |
| Upstream MathJax documents `\operatorname` | DOCUMENTED UPSTREAM | [MathJax macro list](https://docs.mathjax.org/en/stable/input/tex/macros/) | Not live GitHub visual evidence |
| SMPTeX guard catches specified syntax failures | SOURCE-CHECKED LOCALLY | `scripts/test_math_guard.py` (vendored into TLICA); reproducible commands in README | Not a complete parser |
| T00–T21 on GitHub repository Markdown | **PASS — USER-REPORTED VISUAL OBSERVATION (22/22 phone; 22/22 PC)** | User report dated 2026-10-23 EDT; [test card](GITHUB_MATH_TEST_CARD.md) | Exact viewed SHA, browser versions and screenshots not provided; not independently re-observed by assistant |
| GitHub Android-app view of T00–T21 card | **PRESENTATION CONCERN — USER REPORT + SCREENSHOT** | User-supplied long Android app screenshot, 2026-10-23 EDT | Capture is only 72 px wide after attachment processing; no per-strip render failures or root cause demonstrated; app version/commit unknown |
| P00–P05 A/B on mobile repository Markdown | **VISUALLY OBSERVED**: P00/P02/P04 PASS, P01/P03/P05 FAIL | Screenshot supplied Oct 23 2026 EDT; [probe](probes/OPERATORNAME_AB.md) | Client and viewed SHA not visible; wiki/PR/desktop unverified |
| Static PNG image fallback on GitHub Android | **UNVERIFIED ON DEVICE — GENERATED REFERENCE** | [Mobile fallback](MOBILE_APP_FALLBACK.md); built from T00–T21 with source and PNG digests | Math in PNG images can display even when the Markdown TeX parser is absent; PNG display is never a native math-render pass |
| Mathematical semantics of outside research correct | NOT TESTED BY SMPTeX | Requires independent mathematical analysis | Correct appearance does not prove correctness |

## Evidence records

| Date / timezone | ID(s) | GitHub surface | Reference file / provenance | Source preflight | Actual browser observation | Verdict | Screenshot / repro |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-10-23 EDT; time not supplied | T00–T21 | GitHub repo Markdown — phone browser | [Reference source at main@3f1d20d](https://github.com/femboy2112/SMPTeX/blob/3f1d20d5624f0fe32ff60e1016f0039f2aef430f/docs/GITHUB_MATH_TEST_CARD.md); viewed SHA unverified | Existing source preflight | User reports all 22 rendered perfectly | **22/22 PASS · USER-REPORTED** | ChatGPT report; no card screenshot/browser version |
| 2026-10-23 EDT; time not supplied | T00–T21 | GitHub repo Markdown — PC browser | [Reference source at main@3f1d20d](https://github.com/femboy2112/SMPTeX/blob/3f1d20d5624f0fe32ff60e1016f0039f2aef430f/docs/GITHUB_MATH_TEST_CARD.md); viewed SHA unverified | Existing source preflight | User reports all 22 rendered perfectly | **22/22 PASS · USER-REPORTED** | ChatGPT report; no card screenshot/browser version |
| 2026-10-23 EDT; time not supplied | T00–T21 page | GitHub Android app (not phone browser) | [Reference source at main@0ac5091](https://github.com/femboy2112/SMPTeX/blob/0ac509184bba5f95cdfab749f8536712ac285ccd/docs/GITHUB_MATH_TEST_CARD.md); viewed SHA unverified | Same repository math source; no app-targeted static check | User reports bad app presentation; supplied long screenshot is cramped / difficult to inspect | **APP UX CONCERN · USER-REPORTED; STRIP FAILURES UNVERIFIED** | User screenshot in conversation; app version unknown; capture/attachment downscaling may affect readability |
| 2026-10-24 UTC (Oct 23 EDT) | P00/P02/P04 | Mobile repository Markdown | [Reference fixture at main@da7c846](https://github.com/femboy2112/SMPTeX/blob/da7c8463fce31548414ba476c843722daf81bb7e/docs/probes/OPERATORNAME_AB.md); viewed SHA not shown | Non-strict source check | Upright `rank(A)=2` rendered in all three contexts | **PASS · OBSERVED** | User screenshot provided in conversation; exact client unverified |
| 2026-10-24 UTC (Oct 23 EDT) | P01/P03/P05 | Mobile repository Markdown | [Reference fixture at main@da7c846](https://github.com/femboy2112/SMPTeX/blob/da7c8463fce31548414ba476c843722daf81bb7e/docs/probes/OPERATORNAME_AB.md); viewed SHA not shown | Non-strict source check | `The following macros are not allowed: operatorname` appears in all three contexts | **FAIL · OBSERVED** | Same-page positive controls pass |

## Observed counterexample · O-2026-10-23-MOBILE-OPERATORNAME

- **Raw observation:** screenshot supplied in conversation shows all six probes in one mobile GitHub-rendered Markdown view: three `\mathrm` controls correctly display upright mathematics, while the three `\operatorname` challenges fail with an explicit forbidden-macro error.
- **Discrimination:** each same-context A/B pair changes the macro while leaving the expression structure fixed; passing controls reject the rival explanation that GitHub math is globally broken on that view.
- **Provenance boundary:** screenshot does not contain full URL, viewed commit, or exact client. Its text matches the reference fixture at `main@da7c846`, but screenshot-to-commit binding remains **UNVERIFIED**. Date is the user-submission date (not embedded on the screen).
- **Independent historical precedent:** [github/markup #1688](https://github.com/github/markup/issues/1688) reports the same message from 2023. It does not establish behavior for all current GitHub surfaces.
- **Portable policy:** avoid `\operatorname` in ordinary GitHub-targeted Markdown; use tested `\mathrm` for simple upright words. Operator spacing and limits are different; review any rewrite for mathematical meaning.
- **Outstanding:** test wiki, Issue/PR comments, desktop operator A/B behavior and other macros. T00–T21 have now been user-reported passing in phone and PC browsers; capture exact client and immutable URL in a follow-up run.
- **Evidence storage:** original screenshot remains in the user conversation and is not publicly hosted in this repo; a redacted screenshot attachment would strengthen independent reproducibility.

## Test-card observation · O-2026-10-23-CARD-PHONE-PC

- **Raw report:** user stated: 'the 22 card renders perfectly on github from my webbrowser on both phone and pc'.
- **Scope:** all T00–T21 test strips in SMPTeX GitHub repository Markdown; **22/22 visually PASS on phone** and **22/22 visually PASS on PC**, according to the same user's report.
- **Provenance:** submitted on 2026-10-23 (America/New_York). The exact viewed commit SHA, browser names/versions, and screenshots of the test card were not supplied. The source link above is a reference fixture, not a verified identification of the viewed revision.
- **Independence boundary:** phone and PC are two viewing environments but may use the same underlying GitHub MathJax renderer. They are not independent implementations.
- **Claim boundary:** a visually successful reference card does not prove semantic correctness, untested macro support or wiki/PR/Issue rendering. The separate mobile `\operatorname` A/B challenge remains a documented FAIL.

## GitHub Android app observation · O-2026-10-23-ANDROID-APP

- **Raw input:** user supplied a scrolling screenshot described as coming from the **GitHub Android app** and explicitly reported the experience as poor. The supplied image is extremely narrow and compressed at 72 × 1536 pixels, which makes the presentation difficult to audit.
- **Distinguishing control:** the same T00–T21 test card was **user-reported 22/22 visually PASS** in both phone and PC **web browsers**. The native Android app and the phone browser are **different rendering/presentation surfaces**.
- **Unresolved mechanism:** the screenshot alone does not isolate an app MathJax bug, viewport/layout CSS failure, long-screenshot stitching, or upload/image downsampling. No individual strip should be marked as a failed TeX render on this evidence.
- **Policy:** **do not use the GitHub Android app as the visual certification reference for SMPTeX**; use the rendered page in a real web browser. Keep app behavior separately marked as an **uncertified / presentation-degraded user report**.
- **Provenance:** screenshot supplied in conversation (not uploaded into this public repository); exact viewed commit, app build number, and screenshot capture parameters are unavailable.

## TLICA trust dossier observation · O-2026-11-13-TRUST-DISPLAY-ESCAPES

- **Surface and provenance:** assistant-inspected GitHub repository Markdown in desktop Chrome on 2026-11-13 UTC (2026-11-12 America/New_York). Exact immutable URLs, commits, TeX bodies, and per-block outcomes are in the [render observation record](../../research/trust_kappa_rho_phi_2026-11-12/RENDER_OBSERVATION.json).
- **Observed failure:** at commit `37e60fdcdad620892608c7f9c705c29599b0e0c3`, four displays in the trust formalism lost literal set braces or rendered the thin-space escape as a comma. The source guard had passed. Other equations on the page displayed mathematical notation.
- **Narrow repair and control:** at commit `7340d8c9b66e76a0b419f40e9f6d2b63e512dd7a`, those four TeX bodies were unchanged and only their display delimiters changed to fenced math. The assistant visually observed the restored braces and corrected differential spacing in all four blocks. This is a sequential before/after comparison, not a same-page randomized experiment.
- **Verdict:** **VISUALLY OBSERVED PASS for the four repaired blocks.** Markdown escape consumption is a plausible mechanism, not a proven parser-stage diagnosis. The observation does not justify banning dollar-pair displays globally.
- **Cross-surface boundary:** mobile browsers, the native app, wiki, and PR/issue Markdown were not checked. Screenshots remain in the conversation; the record supplies reproducible source and immutable page references. See the [dossier validation](../../research/trust_kappa_rho_phi_2026-11-12/VALIDATION.md) for the separate mathematical and source checks.
- **Addendum observation, O-2026-11-13-TRUST-INLINE-TARGET:** the same record binds a second repair. Six fenced displays rendered in the osmotic/social addendum at `3747ca8283945c29f6096d3285b4ea93b294d11f`, while an assumption containing starred target symbols suffered an inline Markdown collision. Four affected inline expressions were protected with GitHub's dollar-backtick delimiters, without changing their TeX. At `9ebcd65d6215b45978ae07d7d28b15ededb61bd0`, the assistant observed the repaired target subscripts, inequality, and surrounding notation after asynchronous math rendering completed. **PASS for those inspected components**, not a whole-archive or cross-surface certificate.

## How to change a verdict

1. Open the exact **GitHub-rendered** page at an immutable commit. Log SHA, URL, UTC date, and browser.
2. Compare actual rendered output to expected output for each strip. Note whether a *control* passed before interpreting a challenge failure.
3. Preserve screenshots or a reproducible description. Prefer a minimal passing control and a minimal failing case in the **same** Markdown context.
4. Distinguish SOURCE-CHECKED, VISUALLY OBSERVED, SEMANTICALLY REVIEWED. Use **UNVERIFIED** for a stage that did not run and **AMBIGUOUS** for an observed failure whose mechanism cannot be identified.
5. For wiki/PR/issue rendering, run a new check **on that surface** rather than transferring a repo-page result as proof.

**Important:** a GitHub Markdown API result is not necessarily a complete MathJax browser render. Wiki files live in a separate Git repository and require their own audit.

## TLICA archive integration · 2026-10-23

SMPTeX was vendored into the TLICA archive (`docs/github-math/`, `scripts/math_guard.py`,
`scripts/render_mathjax_svg.cjs`, `scripts/mobile_fallback.py`, agent contract) and a
repo-wide scan was run. Findings specific to this integration:

| Claim | Status | Evidence | Limit |
| --- | --- | --- | --- |
| Single-line `$$ … $$` block math renders on GitHub | **DOCUMENTED — SUPPORTED** | GitHub's own math docs put the whole `$$\left(\sum…\right)$$` on one line (WebFetch 2026-10-23) | Not independently re-observed by browser; the guard's `DISPLAY_DELIMITER` is treated as a portability preference, not a TLICA error |
| TLICA live tree, portable source gate | **SOURCE-CHECKED CLEAN** | `make check-math-portable`: 0 real findings over 464 files after fixes | Source-checked only; rendered GitHub view UNVERIFIED |
| TLICA core-equation PNG fallback (E01–E10) | **GENERATED; ONE SPOT-CHECKED BY ASSISTANT** | `assets/mobile-tlica/`, projected from `foundation/3,5` and SHA-pinned; E07 (driven orbit) rendered image inspected and correct | Full 10-image set and all 22 calibration strips UNVERIFIED on an actual Android device |

**Repo-wide scan outcome (2026-10-23).** After excluding the fixtures tree and this
calibration kit, and routing the byte-frozen archive and the author-paused/DOI-frozen
dossiers to advisory, the live tree had 17 real portable findings. Twelve were fixed:
six `TABLE_PIPE` collisions (bra-ket and absolute-value bars inside table-cell math →
`\lvert…\rvert`, `\lVert…\rVert`), four genuine display-delimiter bugs in
`research/tlica_epic_path_geometry_2026-10-03/FOUNDATION_EXTENSION_GATE.md` (lone `$`
on its own line used as a display delimiter → `$$`), and two unpaired currency `$` in
the live one-ring ledgers (→ `\$`). Five unpaired currency `$` in preservation /
author-paused dossiers were left unchanged (a lone `$` renders as a literal on GitHub;
editing preserved or paused work to satisfy a linter is out of scope) and are advisory.

**Not touched.** The frozen foundation (`foundation/0..5_*.md`) was read for equation
projection but not edited; its 130 single-line `$$` display blocks are the
GitHub-documented form and were deliberately left as-is.

## 2026-12-14 · Principia Observatoris

[Exact page URLs, commits and observed outcomes](observer-render-review.json) · [Validation record](../../research/principia_observatoris/VALIDATION.md)

Assistant observations in GitHub's desktop repository preview. The count in the record, where given, is the number of rendered math elements in the article. The reviewed pages had separate checks for literal dollar remnants and selected visual inspections. A count alone cannot certify mathematical fidelity.

| Context | Challenge | Working comparison and meaning |
| --- | --- | --- |
| #19, 865f2e9 to 1478b7b | A focus-weight equation printed raw. Nearby arrow labels collided. | Use backtick-protected inline math and separate labels. Check the dependence on focus, outside contact and the probe set. Normalized pairing kernel sampled again at f09abf9. |
| #31, 1478b7b to 461d39e | O-04 in a display with two star superscripts, as in `B^*(BB^*)`, became a missing-brace error. | The fenced math version rendered both adjoints and the pseudoinverse. The order of incidence factors and the subtraction from identity are unchanged. |
| Veritas and Identitas, 461d39e to f09abf9 | `$d$th` and `lag-$k$` printed raw. | Put the isolated variables after “order” and “lag”. Same difference order and covariance index. |
| Caloris, 461d39e to f09abf9 | The three-row aligned memory expansion with two short strict-inequality sums reported a brace error. | The preceding two-row aligned block worked. Three separate fenced equations with sums from zero through the preceding tick worked. The hidden initial condition and all earlier drives remain. No unique cause attributed to the environment or macro. |
| Coordination, f09abf9 | Nested extrema, cycle lengths, ceiling and error fraction | Visual sample of E3–E4 confirmed the direction of the tolerance test, factor of two and final denominator. |

Coverage is specific to these repository pages. Human review, Android, rendered wiki, PR comment and alternate browser surfaces remain UNVERIFIED. No universal ban or new macro follows.

## 2026-12-14 · Principia Hemisphaeriorum

Desktop GitHub repository preview at [26b8f6d](https://github.com/femboy2112/TLICA/commit/26b8f6d0e8dcd43aba2984fd1cef7d56d276e00a), the first review commit of [#33](https://github.com/femboy2112/TLICA/pull/33). The seven articles had 700 math renderers with 700 math elements, matching the per-file inline and fenced source counts. No literal dollar remnants, missing math children, MathML error nodes or visible parser warnings were detected in those articles.

[Immutable preview URLs](hemispheres-render-review.json)

| Chapter | Elements | Review beyond the count |
| --- | ---: | --- |
| [Bifurcationis](../../research/principia_hemisphaeriorum/BIFURCATIO.md) | 254 | Visual sample of the scaled evolution, negative cubic, slow prefactor, and D3 strict bound with different numerator and denominator offsets. |
| [Bridge](../../research/principia_hemisphaeriorum/BRIDGE.md) | 76 | Visual sample of the squared optimum, negative cross term on the opposed branch, comparison threshold and example costs. |
| [Imprinting](../../research/principia_hemisphaeriorum/IMPRINTING.md) | 119 | Rendered article scan. |
| [Societatis](../../research/principia_hemisphaeriorum/SOCIETAS.md) | 105 | Rendered article scan. |
| [Hemisphaeriorum](../../research/principia_hemisphaeriorum/HEMISPHAERIORUM.md) | 18 | Rendered article scan. |
| [Reconciliationis](../../research/principia_hemisphaeriorum/RECONCILIATIO.md) | 59 | Visual sample of R4's strict drift condition and boundary. |
| [Verificationis](../../research/principia_hemisphaeriorum/VERIFICATIO.md) | 69 | Visual sample of all three aligned rows, checking current versus updated indices and denominators. |

These assistant observations cover one repository surface and selected semantic spot checks. They leave human certification, exhaustive visual review, mobile, wiki and PR body rendering unverified.
