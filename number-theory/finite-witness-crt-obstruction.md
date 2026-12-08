# Finite-witness CRT obstruction

Working handle for a classical proof move; no novelty or priority claim.

**Obstacle:** A finite search suggests a uniformly bounded auxiliary witness might solve every input.

**Move:** For a fixed finite set of candidate witnesses, find a distinct prime-power modulus that excludes each candidate. Use the Chinese remainder theorem to make all of those local exclusions hold for one input, or an entire arithmetic progression of inputs.

**Needs:** Pairwise coprime moduli, a solvable local exclusion congruence for each candidate, and an input domain meeting the resulting residue class. For an Eisenstein norm, a prime congruent to 2 modulo 3 appearing to an odd exponent excludes norm representability; a congruence modulo its square can force exponent exactly one.

**Unlocks:** A rigorous reason that a fixed finite menu of witnesses cannot suffice, even if it covers every input tested so far.

**Breaks if:** Exclusion congruences cannot be solved independently, a modulus also constrains the domain incompatibly, or the claimed obstruction is merely heuristic. Excluding all witnesses in a finite menu says nothing by itself about witnesses outside that menu.

**Public example context:** [Formal Conjectures issue #9678](https://github.com/google-deepmind/formal-conjectures/issues/9678) reports finite search for Sun's polygonal-number classification ([OEIS A255916](https://oeis.org/A255916)). This illustrates why a bounded-witness search is not an unconditional universality proof.

**Status:** Classical CRT and Eisenstein norm criterion; explanatory proof pattern, not a new theorem or a Lean-verified result. No private research payload is included. The open conjecture is not claimed solved.
