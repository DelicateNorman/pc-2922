# Cross-checks and exclusions

The polar calculation obtains a lower bound on the presence tail beyond 4 from the upper regularized gamma functions at shapes 1 to 50 with Poisson weights. It subtracts the exact null tail. For $D(n)$ it uses 64 verified bisections, taking the null CDF at the upper endpoint minus a lower bound on the presence CDF at the lower endpoint from the lower regularized gamma functions, again with 50 positive terms. This replaces the first program's Poisson difference sum. With (3) and (8), the second program obtains lower bounds exceeding
$$
                  0.00023008,\qquad 0.00250735 .
$$
These bounds use the same decision table but different integration errors. Both certificates support the advertised margins.

The first program rejects a missing row, forbidden zero codes, a row accepting every interior observation and reversal of all decisions of one row. The second calculation handles the phase integral explicitly. It does not call the first verifier. The model, table, amplitude concentration bound and interpolation argument are shared. The constants are guaranteed margins, not estimates of the exact optimum.

## What changes at half efficiency?

For a source of independent squeezed pairs of equal brightness and the rounded marginal count rule, [the earlier leading advantage term](https://github.com/DelicateNorman/pc-2922/blob/56a3592026f53f8411c6208cd9101cdd7fc4906a/asymptotic.md) was proportional to $1-1/(2\eta)$. The new source and test use the strong coherent observation twice: to choose an angle for a displacement and to decide whether a click is worth using. Neither the old cancellation nor the new advantage determines the next term of that earlier rule. The coherent component is charged to the same budget as the squeezed signals. Neither receiver measures the environment.

The effective signal $s$ in Theorem 1 is fixed in its first part, whereas in the second part $s=n/N$ is in a compact positive interval once $N$ is fixed. The result for arbitrarily small **fixed** efficiency is not uniform as $\eta\downarrow0$.
