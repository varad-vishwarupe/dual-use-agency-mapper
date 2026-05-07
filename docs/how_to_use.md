# How to Use the Mapper

Practitioner guide for using the dual-use agency mapper as a research, teaching, or governance-analysis tool.

## What this is

An interactive D3 visualization of the AI research-to-deployment pipeline, showing each actor's epistemic distance from harm, agency over outcomes, and the gap between current governance weight and what an agency-aware framework would assign. Built as a companion to the working paper *The Dual-Use Agency Gap* (Vishwarupe et al., 2026).

## What it isn't

- An empirical measurement (the values are derived from the paper's argument, not measured from a population)
- A policy proposal (it surfaces a misalignment between governance and agency; what to do about it is a separate question)
- A blame attribution (the gap analysis is structural, not about specific organisations or people)

## Three ways to use it

### 1. Open and explore (no setup)

Open `index.html` in any modern browser. Click any pipeline stage to see its full agency profile, primary decisions, and real constraints. Use the view-mode buttons to isolate single metrics across all stages.

The visualization works offline if you've cloned the repo and have `data/pipeline.json` alongside `index.html`. If you're hosting it on a static server, the fetch call to `data/pipeline.json` will work out of the box.

### 2. Analyse the data programmatically

```bash
python src/analyze_pipeline.py
```

Prints a tabular report of each actor's metrics, identifies responsibility burdens (where current governance exceeds actual agency) and responsibility voids (where agency exceeds current accountability), and lists the key observations from the dataset.

Use this when you want to pull statistics from the pipeline without rendering the visualisation.

### 3. Customise for your own analysis

Edit `data/pipeline.json` to model a different research-to-deployment pipeline:
- Change the actor list (e.g., add a regulator stage)
- Adjust metric values to match your own analytical position
- Add new key observations
- Modify metric definitions in `metrics_explained`

The visualization re-renders automatically when you reload the page. The analysis script revalidates against the schema.

## Reading the visualisation

**Stage boxes** show one actor each, ordered along the pipeline. Each box has up to four metric bars:

- **Epistemic distance** (blue): how far this actor is from the eventual harm. High = abstract / removed; low = direct contact with affected populations.
- **Agency** (purple): how much this actor can alter the trajectory at this stage. High = strong control; low = constrained.
- **Current governance weight** (white): how much current ethics frameworks expect from this actor. High = primary locus; low = peripheral.
- **Agency-aware governance weight** (orange): where governance weight should sit if accountability followed agency. The paper's argument lives in the gap between this and the white bar.

**Gap indicators** below each stage:
- `+X void` (orange): this actor has more agency than current governance assigns. They can shape outcomes but face minimal accountability.
- `-X burden` (white): this actor carries more governance weight than their agency justifies. They are asked to be accountable for things they cannot control.

## When to use this

**Teaching:** introducing students to dual-use ethics, responsibility distribution, or AI governance. The visual makes the agency-vs-accountability mismatch immediately legible.

**Research:** as a structured way to think about responsibility gaps in your own work or the work you're studying. The schema generalises beyond AI; pipelines in biotech, pharma, finance have similar shapes.

**Policy advocacy:** showing concretely where current frameworks place expectations the actors cannot discharge, and where they fail to place expectations actors are equipped to handle.

**Self-audit:** if your organisation sits somewhere in this pipeline, the relevant stage's `primary_decisions` and `real_constraints` are a useful starting point for thinking about your own ethics responsibilities.

## What the metrics are NOT

The values in `pipeline.json` are not measurements. They are **the paper's analytical position** about how agency, distance, and governance weight distribute across a typical AI research-to-deployment pipeline. Your own analysis might assign different values, and you can edit the JSON to reflect that.

The visualisation is a tool for arguing structurally about these distributions, not for asserting that any specific value is correct.

## Customising for a specific case

To model a specific case (say, the deployment of generative AI in a particular industry), copy `data/pipeline.json` to `data/case_X.json`, edit the actor list to match the actual pipeline you observe, and reload the visualisation pointing to the new file (edit `PIPELINE_DATA_URL` near the top of the script in `index.html`).

The analysis script accepts an optional path argument:

```bash
python src/analyze_pipeline.py data/case_X.json
```

## Limitations

- **Linear pipeline assumption.** Real research pipelines have branching, feedback, and re-use. The linear visualisation simplifies for clarity but loses some structure.
- **Single dimension of agency.** Agency in real pipelines is multi-dimensional (financial agency, technical agency, institutional agency). The single-number metric collapses these.
- **Snapshot, not trajectory.** The framework doesn't model how agency shifts over time as a technology matures. A novel research method has different agency dynamics from a commodified one.
- **Western governance assumptions.** The "current governance weight" reflects predominantly Anglo-academic ethics frameworks (Belmont, IRB, etc.). Other governance traditions distribute responsibility differently.

If you extend the model, note your modifications in the data file's metadata. PRs that propose richer metrics or alternative pipelines welcome.
