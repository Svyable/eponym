# Eponym: a field guide to proof moves

An index of reusable mathematical moves, organized by **where the proof is stuck**. Start with Erdős problems. Each entry records the obstacle, the hypotheses that make the move work, what it unlocks, and a failure mode. Search by those features, not just by name.

Names here are working handles, not eponyms in the historical sense. They do not claim priority. Classical inputs are credited, and written arguments, Lean checks, and open implications are kept separate.

## When two witnesses need to agree but look different

### Boundary-data shortcut
**Obstacle:** Two factorizations produce different zero-free remainders, and the downstream argument needs their center norms to agree.
**Move:** Compare the harmonic log-moduli on the boundary and take circle averages. If only nonnegativity of the center deficit is needed, use the boundary inequality directly; a second witness is unnecessary.
**Needs:** Nonvanishing and harmonic log-modulus through the closed disk, plus matching boundary moduli for the comparison.
**Breaks if:** A zero makes the log-modulus singular; boundary values alone then do not determine the same harmonic remainder.
**Example and status:** [Erdős #514 Hall assembly](https://github.com/Svyable/erdos-514/pull/42). This is a written reduction using the classical mean-value property. No independent Lean check is claimed for this particular shortcut.

## When a local counting estimate must control a large weighted band

### Prime-window transfer
**Obstacle:** A weighted sum samples primes on a broad, shifting offset band; pairwise correlation estimates are not available.
**Move:** Bracket relative windows by fixed-length windows, use a common mean-square bound for the shifted block counts, and add those errors by Minkowski. Treat thin boundary bands separately.
**Needs:** A fixed-window length small compared with the lowest retained offset, near-constant weights within each block, a common range containing every shift, and control of the clipped tails.
**Breaks if:** A pointwise-in-shift asymptotic has no common error control, or primes are no longer the only objects in the band.
**Example and status:** [Erdős #460: prime-only tail](https://github.com/Svyable/erdos-460/blob/28136f7d68c8e0624b241f1d6a0c61048649d23f/research/PrimeWindowTransfer.md). Written proof using Zaccagnini's short-window prime estimate and Li's sieve bound. The large-offset contribution is 1/2 + o(1) in dyadic mean square. The middle-scale fluctuation and pointwise conjecture remain open.

## When a conformal map might stretch the beginning of every candidate path

### Omitted-point leash
**Obstacle:** The angle chosen later must still have a short initial radial segment.
**Move:** Re-center Koebe quarter at each interior point to convert an omitted value into a differential inequality. A monotone weighted squared distance then controls speed uniformly on the first eighth of every ray.
**Needs:** Holomorphic injectivity on the disk and an omitted point at finite distance from the starting image.
**Breaks if:** Injectivity is lost or the initial-segment estimate is extrapolated to the full radius.
**Example and status:** [Erdős #514: central short-ascent bound](https://github.com/Svyable/erdos-514/blob/bff778de891986b4d1d4dd51ca15fe7722b0c38a774c70bb89b686f8b8c450bd/research/ShortAscentKoebeCentral.md). Written proof using classical Koebe quarter. The existing external Lean proof has not been replayed on the Erdős repository's pin.

## When local obstructions might not coexist globally

### Finite-prime saturation
**Obstacle:** A lower bound from an Euler product need not be sharp if its worst local residue patterns cannot occur together.
**Move:** Prescribe the small-prime patterns; at large primes forbid collisions as well as the original conflicts.
**Needs:** Local compatibility on the prescribed primes and a positive-density extension lemma at the other primes.
**Breaks if:** The extension lemma lacks global tail control, or an argument needs a uniform bound on the size of the realizing seeds.
**Example and status:** [Erdős #1103/#1109: squarefree extension pressure](erdos/squarefree-extension-pressure.md). Written proof of the exact minimum of the legal-extension density for a seed of size k, with its leading exponential rate. This does not settle the infinite growth question.

## When one pair of statistics must bound two different norms

### Hardy split-tail sandwich
**Obstacle:** A ratio of two matrix norms must stay at most 1 uniformly in dimension, but no single estimate controls numerator and denominator at the same time across the middle range of the spectrum.
**Move:** Split the spectrum into a head and a tail, and summarize the tail by the same two statistics (its mass and a moment). Bound the numerator from above and the denominator from below with those statistics. The bracket is affine in one statistic and decreasing in the other, so a finite box cover of the middle strip, checked in certified arithmetic, closes the ratio for every dimension at once.
**Needs:** A dimension-free comparison (for example a gamma-tail or Jensen bound) for each side, monotone dependence of the dimension factor so one cutoff dimension covers everything above it, and separate arguments for the low and high ends of the strip.
**Breaks if:** The two tail bounds depend on the dimension, or the strip near its lower edge contains spectra that can only occur in smaller dimensions. There the margin vanishes; for n = 33–34 the cover fails near m = 1/4 unless q ≥ 1/6 is enforced.
**Example and status:** [Kovalev's real upper Hardy inequality (6.6), all n ≥ 3](https://github.com/Svyable/unsolved-math-lab/blob/50767eb6cb6b14099d5b31e8db507b3ec918fefe/research/hardy-matrix-upper/ALL-DIMENSIONS.md), from arXiv:2607.17373 §6. The proof is computer-assisted and unrefereed. An [independent audit](https://github.com/Svyable/unsolved-math-lab/pull/20) found no gap: it replayed the 244 boxes in ball arithmetic and Lean-checked 20 supporting lemmas, including the sandwich and the box coverage. The Lean check ran locally and is not in CI. The extremal-spectrum bound, the monotonicity of F_n and the half-moment integral are checked by hand only.

## Entry template

- Working name and the obstacle in plain language
- Exact inputs and conclusion
- What fails when an input is removed
- Example with a permanent source link
- Prior art and verification status
