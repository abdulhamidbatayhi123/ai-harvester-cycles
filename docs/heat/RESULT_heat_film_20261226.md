# Result of PLAN_heat_film_20261226.md (run once, 2026-12-26)

| test | rule | R2 | R1 (sensitivity) |
|---|---|---|---|
| 1. HEAT at least 10 % better than ISO | 7 of 8 folds | 5 of 8: FAIL (median ratio 0.82) | 5 of 8 (0.83) |
| 2. HEAT as good as B0 with half the constants | median ratio <= 1.05 | 1.10: FAIL | 1.18 |
| 3. Fit at 27 C, predict 60 C: at least 10 % better than ISO | 7 of 8 folds | 8 of 8: PASS (0.71) | 8 of 8 (0.73) |

a > 0 in every fold (0.125 to 0.25). By the plan's rule (test 1 or 3 failing) the heat explanation is NOT supported as
stated. Test 3 passed, so a term of this form carries the temperature dependence better than isothermal diffusion,
but the model is worse than B0 in 6 of 8 folds. Any refined model on these data is exploratory.
Only change to the script after the plan commit: the number of workers is read from the environment.

**Correction to the plan's last sentence.** The plan says no sample temperature was recorded. The exports do hold a
column "Sorption Temp. [celsius]". Over 148 runs its median total range is 0.2 C, also while the preheater is at 80 to
100 C, and it does not move with humidity steps. It therefore does not follow the sample, and it can neither support
nor exclude self-heating.
