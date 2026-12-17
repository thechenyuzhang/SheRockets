# SheRockets · What would you change on your second launch?

A learner builds a rocket, watches it fly and sees **Try Again**. That button is an opportunity to make a prediction. If I keep the engine but lighten the rocket, will it go higher? What would convince me that my explanation was right?

I prototyped and compared interaction designs for girls exploring STEM in K–12, including a tutor character, mission-based progression and a short path from feedback to a new attempt. Our team also asked **125 parents of K–12 daughters** to choose between product concepts. That study helps decide which experiences to test with learners. Learning itself is still an open question.

![125 parents made eight choices each, yielding 1,000 paired decisions.](docs/project-overview.png)

## Try changing just one thing

1. Open the [rocket builder](src/app/components/RocketBuilder.tsx), pick a design and predict what will happen. Record the mass, thrust and fuel.
2. Follow the [launch animation](src/app/components/LaunchSimulation.tsx). On the [results screen](src/app/components/Results.tsx), write down the reported maximum altitude.
3. Choose **Try Again** and swap one part. Did the swap affect more than one property? Predict the direction of the change before launching again.

Here is a worked example using invented inputs to the results screen, with positive fuel in both rounds.

| Attempt | Thrust | Mass | Displayed altitude calculation |
|---|---:|---:|---:|
| Original design | 120 | 100 | 120 ÷ 100 × 1,000 = 1,200 |
| Lighter design | 120 | 80 | 120 ÷ 80 × 1,000 = 1,500 |

A 20% reduction in mass gives a 25% increase in this score. **Could the learner explain why?** The result screen recomputes altitude from thrust and mass. The animation uses a different calculation that includes fuel mass and gravity. Treat the displayed value as a game score. A useful next design change would carry the observed peak from the simulation into the results screen, so the feedback and the flight describe the same event.

## Which design would parents choose?

We varied seven attributes across paired concepts, covering price, tutor persona, role play, storytelling, colors and the wording of success and failure messages. Each parent made eight choices. The resulting **1,000 comparisons** come from 125 people.

The largest coefficient in the [corrected analysis](data_analysis/final_robust_conjoint_results.csv) belongs to free pricing. Among non-price attributes, tutor persona, role play and storytelling had larger estimated contrasts than the wording of either message. Those choices suggest a study design. Keep price and mission fixed, vary the learner's role, and ask children to explain a new rocket design before and after playing. Score both explanations with the same rubric.

The [original survey summary](data_analysis/FINAL_RESULTS_SUMMARY.md) uses different comparisons. The [analysis notes](data_analysis/ANALYSIS_LOGIC_CORRECTIONS.md) explain why both options in each pair matter. In the [paired analysis](data_analysis/final_robust_conjoint_analysis.py), the role-play coefficient of 0.1542 is multiplied by 25 to give an approximate 3.85 percentage points. That number describes a modeled preference contrast. It cannot estimate a child's gain in understanding.

<details>
<summary>Run the Next.js prototype and verify the survey exports</summary>

With Node.js and npm installed, start the Next.js development server from the repository root.

```sh
npm ci
npm run dev
```

Open [localhost on port 3001](http://localhost:3001). The [optional tutor](AI_TUTOR_SETUP.md) requires separate configuration. The two-round activity above is a suggested exercise. The data check below runs separately from the game.

To inspect the saved tables without printing individual responses, run the [table check](data_analysis/check_tables.py).

```sh
python3 data_analysis/check_tables.py
```

The input contains 125 data rows, the final conjoint table has 8 rows and the corrected attribute table has 17. Each file counts a different unit. Treating these as three participant counts would misrepresent the study.

</details>

[Game design notes (archive)](https://github.com/thechenyuzhang/SheRockets/blob/389e03162240169bdbb5b83c028edcec168c5444/README.md)

[Chenyu Zhang](https://www.chenyuzhang.com/) · [More projects](https://www.chenyuzhang.com/#home)
