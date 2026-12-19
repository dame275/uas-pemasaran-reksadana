"""A/B test SIMULASI (bukan kampanye nyata). Benih acak tetap agar reproducible."""
import math, numpy as np
from scipy import stats
rng = np.random.default_rng(2026)
n, pA, pB = 15000, 0.030, 0.036
xa, xb = rng.binomial(n, pA), rng.binomial(n, pB)
ra, rb = xa / n, xb / n; pp = (xa + xb) / (2 * n)
z = (rb - ra) / math.sqrt(pp * (1 - pp) * 2 / n)
p = 2 * (1 - stats.norm.cdf(abs(z)))
se = math.sqrt(ra * (1 - ra) / n + rb * (1 - rb) / n)
ci = (rb - ra - 1.96 * se, rb - ra + 1.96 * se)
need = ((1.96 + 0.8416) ** 2 * (pA * (1 - pA) + pB * (1 - pB))) / (pB - pA) ** 2
print(f"A={xa}/{n} ({ra:.2%})  B={xb}/{n} ({rb:.2%})  z={z:.2f}  p={p:.4f}")
print(f"selisih={100*(rb-ra):.2f} pp  CI95=[{100*ci[0]:.2f}; {100*ci[1]:.2f}] pp  lift={rb/ra-1:.1%}")
print(f"kebutuhan sampel per varian = {need:,.0f}")
