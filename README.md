# SheRockets • Build, launch, revise

A learner assembles a virtual rocket, watches a launch and revisits the design after seeing the result. The teaching question is whether the learner can explain the effect of changing one part.

## How it works

Start at [RocketBuilder](src/app/components/RocketBuilder.tsx), follow the design into [LaunchSimulation](src/app/components/LaunchSimulation.tsx), then inspect [Results](src/app/components/Results.tsx). The [tutor](AI_TUTOR_SETUP.md) has separate service requirements.

Run the Next.js development server on port 3001. Try changing one component at a time. Compare the two result screens before asking the tutor for an explanation. Keep external AI features disabled for a local walkthrough.

## Inspect the survey exports

```sh
python3 data_analysis/check_tables.py
```

The input contains 125 data rows. The final conjoint file has 8 rows and the corrected attribute file has 17. Each table has a different unit of analysis.

## Local setup

```sh
npm ci && npm run dev
```

## Results and limits

The [conjoint summary](data_analysis/FINAL_RESULTS_SUMMARY.md) reports stated preferences. The [analysis corrections](data_analysis/ANALYSIS_LOGIC_CORRECTIONS.md) matter when interpreting earlier tables. These data cannot establish learning gains.

[Game design notes at the original revision](https://github.com/thechenyuzhang/SheRockets/blob/389e03162240169bdbb5b83c028edcec168c5444/README.md)
