# Frequent itemset mining

## Run and test

From the repository root, use a virtual environment with Python 3.13 and assertions enabled. After installation the study runs offline. The kernel needs local loopback and a writable checkout.

```sh
python -m pip install -r requirements.txt
python -B run.py
```

This runs [the notebook](study.ipynb) in a fresh kernel and checks all four miners against exhaustive counts. It compares all five rule records and all 2,352 trials with the saved CSVs, excluding timings and memory peaks. Add `--save` only to replace the notebook and both CSVs.

## Reading the results

- [trials.csv](trials.csv): match rows by dataset, support threshold, seed and trial to compare runtime or peak memory. The order experiment measures how the same items behave in different sequences.
- [rules.csv](rules.csv): for each cuisine and payment method, `a` and `b` count listings with each tag, and `ab` counts listings with both. Confidence is `ab/a`. Lift is `ab × n / (a × b)`.

## References

* Agrawal and Srikant, [Fast Algorithms for Mining Association Rules](https://www.vldb.org/conf/1994/P487.PDF), VLDB 1994.
* Zaki et al., [New Algorithms for Fast Discovery of Association Rules](https://cdn.aaai.org/KDD/1997/KDD97-060.pdf), KDD 1997.
* Mokkadem, Pelletier and Raimbault, [Expert Systems with Applications 236, 121321](https://doi.org/10.1016/j.eswa.2023.121321), 2024.

[Restaurant and chess data](CREDITS.md)
