# Public tests, Lab 3

```bash
pip install pytest          # once
python3 -m pytest PR3/pruebas -q
```

They check the contract (valid permutations, budget respected, use of the `Evaluador`, a
correct 2PCX crossover, also checked
with the example from unit 8) and the minimum quality: reaching the known optimum of
`PR3-M-08p` (126) and `PR3-M-10p` (154), and beating random sampling at the same budget.
**Passing them is the minimum, not the mark**: marking adds further tests on the large
instances.

By default they test `PR3/Lab3_26-27_ES.ipynb`; with `SSII_ENTREGA=...` you can test
another file, such as `PR3/Lab3_26-27_EN.ipynb`.

Two things worth remembering, because they are checked:

* every evaluation goes through `ev.coste`, never through `coste_recorrido` directly;
* the convergence curve stores the best cost so far, so it can never go up.

> The failure messages are in Spanish: the test suite is shared by all groups, so that
> everyone is marked with exactly the same checks.
