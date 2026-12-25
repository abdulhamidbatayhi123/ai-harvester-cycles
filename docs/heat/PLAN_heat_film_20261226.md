# Analysis plan: does self-heating explain what the shared rate constant misses?

Written and committed on 2026-12-26, before any fit of the heat model.

**Why.** Bezrukov et al. (2023) already state that uptake of thin powder layers in their instrument is limited by
diffusion through the gas to the bed surface, that k is independent of the material, and that the rate depends on gas
flow and sample mass. That is their result, not ours. If gas diffusion alone set the rate, k'' would scale with
temperature as D(T) psat(T)/T.

**What had been seen before writing this (so this is not a blind test).** The stored in-sample k'' of the eight
sorbents (results/prefreeze/reproduce_b0.json): the median 60/27 C ratio is about 4.1 (uptake) and 3.4 to 3.6 (release),
against about 6.1 expected for isothermal gas diffusion. All these trajectories were used in the earlier study. The
flow, packing and particle-size runs have not been analysed by us.

**Hypothesis.** Sorption releases heat, the sample warms, and the vapour pressure over it rises (the reverse for
release). For a gas film that carries both vapour and heat, the film thickness cancels and

    rate = (C Phi(T)/m) (RH_flow - RH_bed) / (1 + a beta(T, RH_bed)),
    Phi = D psat/T relative to 27 C,  beta = [D/(R T)] p_bed [Q/(R T^2)] [Q/lambda],  p_bed = RH_bed psat/100.

a = 1: heat leaves only through the same film as the vapour. 0 < a < 1: extra heat loss (pan, radiation). a = 0:
isothermal. Constants fixed now: D = 1.87e-10 T^2.072 m2/s (1 atm), Q = 50 kJ/mol, lambda = 0.0262 (27 C) and
0.0286 (60 C) W/m/K, Buck psat.

**Models** (adsorption branch, dry-mass rule R2, same segments and metric E as before)
- ISO: C only (a = 0), one number for both temperatures and both directions.
- HEAT: C and a, two numbers for everything.
- B0: four constants (temperature x direction), the published model.

All fitted on the same grid (40 log-spaced C in 0.06 to 1.5; a in 0, .125, .25, .375, .5, .75, 1, 1.5) by the mean
over training sorbents and strata of the per-stratum median E. Leave one sorbent out, eight folds (composites join
their parents' fold as before and are not scored).

**Tests** (score = mean over the four strata of the held-out median E)
1. HEAT against ISO: HEAT must be better by at least 10 % in at least 7 of 8 folds, with a > 0 in every fold.
2. HEAT against B0: "as good with half the constants" if the median ratio HEAT/B0 is at most 1.05;
   "better" if HEAT is at least 10 % better in at least 7 of 8 folds.
3. Temperature transfer: fit on 27 C only, predict 60 C on the held-out sorbent. HEAT must beat ISO by at least 10 %
   in at least 7 of 8.
If test 1 or 3 fails, the heat explanation is not supported by these data and we say so. Sensitivity (no decision):
rule R1. Heat cannot be separated here from another cause with the same dependence on temperature and
RH_bed; no sample temperature was recorded.
