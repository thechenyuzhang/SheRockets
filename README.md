# SheRockets · Can you explain your second launch?

A learner sees a launch result and presses **Try Again**. What should they change, and why? SheRockets is a browser-based learning prototype that lets learners build a virtual rocket, watch a launch and compare the result with their original prediction.

## Who the game is for

The design started with a question about making STEM exploration inviting for girls in K–12. A mission gives the learner a reason to make a prediction. The result screen gives them something specific to revisit when a prediction is wrong. The builder, animation and retry path make that sequence visible without requiring an explanation from a tutor on every attempt.

## Try a two-round challenge

1. Build a design in the [builder](src/app/components/RocketBuilder.tsx). Before launching, write down one prediction about the result.
2. Watch the [simulation](src/app/components/LaunchSimulation.tsx). On the [results screen](src/app/components/Results.tsx), record the displayed mass and maximum altitude.
3. Choose **Try Again** and change one part. Predict whether the displayed altitude will rise, fall or stay the same. Compare the two screens and explain any surprise.

Changing one part can move several displayed values at once. That makes the second round a useful place to ask which values changed together and what a third attempt could help clarify.

## Why the results screen matters

The result screen puts the outcome, design statistics and another attempt in the same place. A learner can point to a specific difference between attempts. The displayed altitude comes from a simplified game rule and should be read as a score within this prototype.

## What the survey can tell us

The project team collected stated preferences from 125 parents of K–12 daughters. Each respondent faced eight paired choices. Those 1,000 choices are repeated observations from the same 125 people. The study materials explore which versions of the experience respondents preferred. For example, the [survey summary](data_analysis/FINAL_RESULTS_SUMMARY.md) compares concepts with and without role play. The [analysis notes](data_analysis/ANALYSIS_LOGIC_CORRECTIONS.md) explain why each paired choice needs to be treated as a comparison.

Preference and learning are separate questions. To test learning, one option would be to ask learners to explain a new design before and after playing, then score both explanations against the same rubric.

## Run locally

With Node.js and npm installed, start the Next.js development server from the repository root.

```sh
npm ci
npm run dev
```

Open [localhost on port 3001](http://localhost:3001). The [optional tutor](AI_TUTOR_SETUP.md) requires separate configuration. The walkthrough above is a proposed activity. The local review checked the survey exports and did not verify a complete playthrough.

To inspect the saved tables without printing individual responses, run the [table check](data_analysis/check_tables.py).

```sh
python3 data_analysis/check_tables.py
```

The input contains 125 data rows, the final conjoint table has 8 rows and the corrected attribute table has 17. Each file counts a different unit. Treating these as three participant counts would misrepresent the study.

## Reading the two analyses

The [corrected results](data_analysis/final_robust_conjoint_results.csv) list a positive coefficient of about 0.154 for the role-play contrast. The [analysis script](data_analysis/final_robust_conjoint_analysis.py) encodes the two alternatives in a pair and scales the fitted coefficient by 25 for its approximate percentage-point column. That is how the table arrives at roughly 3.85. It is a model-derived estimate of preference under that coding.

The earlier report uses different comparisons. Before citing an effect, check which attribute level, reference and analysis produced it. A preference for a particular story could help choose a design to test next. Measuring whether learners can explain their reasoning would still take a separate study.

[Game design notes (archive)](https://github.com/thechenyuzhang/SheRockets/blob/389e03162240169bdbb5b83c028edcec168c5444/README.md)

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
