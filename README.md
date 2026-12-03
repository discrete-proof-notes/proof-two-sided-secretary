# Strong cooperation in the two-sided secretary problem

[Original question / 原题](https://doi.org/10.1287/opre.1070.0403)

**Theorem.** The optimal expected rank V₁ under strong cooperation in Eriksson, Sjöstrand and Strimling's two-sided secretary problem satisfies V₁/√N → √3/2. This proves Conjecture 1 of the 2007 journal article. Its weak-cooperation asymptotic √(27/32) was already proved by the authors. [Published article, §§3.1 and 3.2](https://doi.org/10.1287/opre.1070.0403)

Write v_r=V_r/(N+1). Then v_N=1/2. At round r the two observed ranks i,j are independent and uniform on {1,…,r}. On accepting the pair, their normalized mean expected final rank is (i+j)/(2(r+1)). The journal's strong-cooperation rule compares this figure with v=v_(r+1). Thus

    v_r = v − H_r(v),
    H_r(v) = r^(−2) ∑_(i,j=1)^r (v−(i+j)/(2(r+1)))₊.

All values are positive and at most 1/2. Put m=⌊2(r+1)v⌋≤r+1. Terms on the boundary contribute zero, and all positive pairs with i+j≤m are in the r-by-r square. There are m(m−1)/2 pairs there, with sum of i+j equal to m(m²−1)/3. Consequently

    H_r(v) = [v m(m−1)/2 − m(m²−1)/(6(r+1))]/r².                  (1)

In particular H_r(v)≤8v³ because the number of contributing pairs is at most (2(r+1)v)²/2. At least half the r² pairs have i+j≥r+1 and leave the continuation value v unchanged. Hence v_r≥v/2. Define D_r=v_r^(−2)−v_(r+1)^(−2). The identity

    D_r = (H_r(v)/v³) · (2−H_r(v)/v)/(1−H_r(v)/v)²

gives 0≤D_r≤64. Telescoping from v_N=1/2 yields v_r≥(4+64N)^(−1/2) for every r.

Fix any ε∈(0,1/2). For εN≤r≤(1−ε)N we have rv_(r+1)→∞ uniformly by that lower bound. Also v_(r+1)→0 uniformly there. Indeed, for any fixed η∈(0,1/2), a step with v≥η and r sufficiently large has H_r(v) bounded below by a positive constant depending only on η. Restrict the sum to i,j≤⌊ηr/2⌋: the summand there is at least η/2. If v_(r+1)≥η then all subsequent continuation values are at least η by monotonicity. There are at least εN−2 subsequent steps on the indicated range, contradicting the total possible decrease of at most 1/2 for large N.

It follows that m/(2(r+1)v)→1 uniformly in this range. Dividing (1) by v³ gives H_r(v)/v³→2−4/3=2/3. Since v→0, also H_r(v)/v→0, and therefore D_r→4/3 uniformly. The at most 2εN+O(1) steps outside this range have bounded D_r. Averaging over all steps and then taking ε↓0 gives

    v₁^(−2)/N = [4+∑_(r=1)^(N−1)D_r]/N → 4/3.

Rescaling V₁=(N+1)v₁ gives the claimed constant. No rate of convergence is needed. The accompanying calculation compares the closed round sum with the original rule at small N. AI-assisted proof for independent review.


## Reproduce

- `python batch3-secretary-check.py`
