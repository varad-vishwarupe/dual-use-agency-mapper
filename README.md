# dual-use-agency-mapper

> **Interactive D3 visualisation of the dual-use AI research-to-deployment pipeline. Maps where agency lives, where governance weight currently sits, and where the gaps are.**

This is the runnable companion to the working paper *The Dual-Use Agency Gap: Missing Actors in Technical AI Governance Access Architectures* (Vishwarupe et al., 2026). It operationalises the paper's argument as a visualisation that can be explored, modified, and applied to specific governance cases.

The thesis: standard dual-use ethics frameworks place primary normative weight on the original researcher, but agency over downstream outcomes lives much further along the pipeline. This mapper shows the gap concretely.

---

## What's here

```
dual-use-agency-mapper/
├── index.html                  # the interactive visualisation
├── data/
│   └── pipeline.json           # actor profiles, metrics, key observations
├── src/
│   └── analyze_pipeline.py     # validation + gap analysis tool
├── docs/
│   └── how_to_use.md           # practitioner guide
├── examples/
│   └── (case studies for specific deployments)
├── README.md
├── LICENSE                     # CC BY 4.0 (data, docs); MIT (code)
└── .gitignore
```

---

## Quick start

**Open the visualisation:**

```bash
git clone https://github.com/varad-vishwarupe/dual-use-agency-mapper
cd dual-use-agency-mapper
python3 -m http.server 8000
# open http://localhost:8000 in your browser
```

(Python's built-in HTTP server works because the page fetches `data/pipeline.json`. Opening `index.html` directly via `file://` may run into CORS restrictions in some browsers.)

**Run the analysis script:**

```bash
python3 src/analyze_pipeline.py
```

Prints actor profiles, gap analysis, and key observations to terminal. Standard library only - no install required.

---

## What you see

The visualisation shows six pipeline stages:

1. **Original Researcher** - develops the method, decides whether and how to publish
2. **Publisher / Reviewer** - editorial gatekeeping
3. **Downstream Developer** - integrates into a product
4. **Hosting Platform** - distributes the product
5. **Deploying Organisation** - deploys to a specific operational context
6. **End User** - interacts with the deployed system

Each stage has four metrics:

- **Epistemic distance** from harm (high = abstract; low = direct contact)
- **Agency** over outcomes (high = strong control; low = constrained)
- **Current governance weight** (where ethics frameworks place expectations today)
- **Agency-aware governance weight** (where weight should sit if accountability followed agency)

The gap between the last two is the paper's central argument. It surfaces visually as orange "void" indicators where actors have agency but face minimal accountability, and white "burden" indicators where actors face accountability they cannot discharge.

---

## What you can do with it

- **Explore the visualisation interactively.** Click stages to see decision profiles and constraints.
- **Customise for your own analysis.** Edit `pipeline.json` to model a different pipeline.
- **Run gap statistics.** `python3 src/analyze_pipeline.py` produces tabular reports.
- **Cite in papers or talks.** The visualisation generates from the JSON, so it's reproducible and modifiable.
- **Use in teaching.** The visual makes the agency-accountability mismatch legible in seconds.

See `docs/how_to_use.md` for full guidance.

---

## What this is NOT

- **Not empirical data.** The metric values are the paper's analytical position, not population measurements.
- **Not a policy framework.** It surfaces a structural mismatch; what to do about it is a separate (harder) question.
- **Not a blame map.** The structural argument is about architecture, not about specific organisations or people.
- **Not domain-specific.** The pipeline shape generalises beyond AI; you can adapt it for biotech, pharmaceuticals, finance, or other dual-use technologies.

---

## Citation

```bibtex
@misc{vishwarupe2026mapper,
  title  = {dual-use-agency-mapper: An Interactive Visualisation of
            Responsibility Distribution in AI Pipelines},
  author = {Vishwarupe, Varad},
  year   = {2026},
  howpublished = {GitHub repository},
  url    = {https://github.com/varad-vishwarupe/dual-use-agency-mapper}
}
```

When using this substantively, also cite the working paper:

```bibtex
@article{vishwarupe2026agency,
  title  = {The Dual-Use Agency Gap: Missing Actors in Technical AI
            Governance Access Architectures},
  author = {Vishwarupe, V. and Shadbolt, N. and Jirotka, M. and Flechais, I.},
  year   = {2026},
  journal = {ICML 2026 (working paper)}
}
```

---

## Licence

- **Visualisation, data, documentation:** CC BY 4.0
- **Python utilities:** MIT

See `LICENSE`.

---

## Status

**v1.0 release.** Six-actor pipeline with full metric set. Validation and analysis tooling tested. Visualisation works in any modern browser.

For correspondence: see [varad-vishwarupe.github.io](https://varad-vishwarupe.github.io).

*Shree Swami Samarth.*
