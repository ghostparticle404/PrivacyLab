# PrivacyLab: Data Protection & Governance Academy

An interactive, self-paced educational academy focused on the GDPR, with comparative coverage of California's CCPA as amended by CPRA and China's PIPL. The course explores data protection from foundational concepts through applied governance and privacy engineering.

## Learning features

- 12 modules and 48 lessons with measurable outcomes, original explanations, concept maps, worked examples, application prompts and references.
- 240 flashcards with local spaced-review scheduling.
- 144 lesson knowledge checks, 120 reverse-direction module review questions, and a separate 60-question cumulative scenario bank.
- Data transformation, lawful basis, DSAR, breach and DPIA labs, GDPR Article Explorer, and module case challenges.
- NovaHealth: fictional healthcare privacy audit dossier, 11 downloadable CSV templates and a self-evaluation rubric.
- Browser-local learning progress with no accounts, trackers or external runtime dependencies. No actual patient/client data should be entered in exercises.
- Markdown versions of every lesson, and machine-readable JSON for reuse and maintenance.

## Run locally

Open `docs/index.html` in a modern browser. Alternatively, from the repository root:

```bash
python3 -m http.server 8000 --directory docs
```

Open `http://localhost:8000`. No packages, API keys, network calls or project build are required for the shipped website.

## Publish on GitHub Pages

1. Create a repository (suggested name: `privacylab`). Upload or push the contents of this directory, not a nested ZIP file.
2. In the repository **Settings → Pages**, select **Deploy from a branch**, then your `main` branch and `/docs` folder. Save.
3. Wait for GitHub Pages to publish and use the URL shown in Pages settings. Verify the learning site, source links and mobile layout. GitHub's current [publishing source documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) explains the settings.

The site is static and uses relative file paths, so project-site subpaths work. A `.nojekyll` file prevents the publishing layer from modifying generated content. GitHub Pages is a public hosting service; review what you are publishing before enabling it.

## Curriculum

| Module | Title |
|---|---|
| 01 | Your Data, Your Rights |
| 02 | Not All Data Is Equal |
| 03 | Inside the GDPR |
| 04 | When Is Data Processing Lawful? |
| 05 | Taking Control of Your Data |
| 06 | Building Secure Organizations |
| 07 | Hacking Human Trust |
| 08 | When Things Go Wrong |
| 09 | Privacy by Design and Default |
| 10 | Risk, Compliance and Accountability |
| 11 | AI, Algorithms and Your Privacy |
| 12 | Privacy Without Borders |

The 25-minute lesson time is a suggested study allocation including exercises and review, not 25 minutes of video or reading. The course is about 20 hours of core study, with capstone and additional review time beyond that. Module and flashcard review intentionally revisit learned concepts to encourage retrieval and retention. The final bank uses independent application scenarios.

## Repository organization

```text
docs/                       # Ready-to-host static site
  index.html
  assets/                   # CSS, JS, generated course JSON and brand SVG
  read/                     # 48 generated Markdown lesson notes
  resources/                # Fictional dossier and capstone templates
src/                        # Editable authored content tables
  curriculum.txt            # Scope, objectives and planned assets
  lessons.tsv               # Instruction, concepts, scenario, feedback, practice
  final.tsv                 # 60 independent final assessment questions
scripts/build.py            # Deterministic content generator (Python stdlib)
scripts/validate.py         # Curriculum, assessment and file integrity checks
curriculum/                 # Original Excel planning baseline
.github/workflows/check.yml  # Continuous integrity check on push / pull request
```

Edit the source content in `src/`, then rebuild and run validation:

```bash
python3 scripts/build.py
python3 scripts/validate.py
```

The Excel curriculum tracker is the planning baseline. Implemented site paths use the simpler static web directory rather than the initially proposed MkDocs structure. Individual lessons have stable IDs; generated files should be regenerated instead of hand-edited. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Privacy, accuracy and accessibility

See [PRIVACY.md](PRIVACY.md) for the learning platform's privacy practices. The course targets WCAG 2.2 AA, uses semantic controls, keyboard navigation, visible focus, non-color-only feedback, and text-based concept maps. An independent accessibility audit remains necessary before claiming conformance.

**Status:** 0.9.0 complete first-draft curriculum and working platform. This educational material is not legal advice or a recognized certification. Each jurisdiction, scope, exception, guidance and effective date must be confirmed for real applications. Obtain independent legal and accessibility review before publishing a 1.0 release. Source links are provided in the lessons and site source library.

The project teaches original, independently written examples and questions; it does not reproduce the source exam screenshots or a proprietary certification question bank. No images or actual private records are included from that exam.

## Licensing

The owner should choose the desired code and educational-content licenses before public release. See [LICENSE-OPTIONS.md](LICENSE-OPTIONS.md) for a recommended option. External references remain subject to their own terms.
