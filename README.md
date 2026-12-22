# Frequent itemset mining

**Semester Project · CS478 Design and Analysis of Algorithms**

Which combinations of tags appear together often enough to count as a pattern? Testing every possible combination quickly becomes expensive. I compared four algorithms that find the same frequent sets and measured how much work each one does to get there.

[Open the notebook](study.ipynb) · [Run the experiments](METHODS.md) · [Data credits](CREDITS.md)

How much work can Apriori save just by changing the order of the items?

I treated each of 522 [restaurant listings](https://doi.org/10.24432/C5DP41) as a basket of cuisine and payment tags. At 1% support, a combination had to appear in at least six baskets.

With payment tags first, Apriori proposed **1,457 joins**. With cuisines first, it proposed 741. Starting with the rarest tags took just 727. All three orders tested 726 candidates after pruning and found the same 299 frequent itemsets.

![Candidate joins counted and rejected by Apriori, rare-first Apriori, SufRecInd and Eclat at 1% support](joins.png)

Fewer joins didn’t always mean a faster run. On [chess positions](https://doi.org/10.24432/C5DK5C), rare-first saved joins in all 16 starting orders, but the median paired runtime change favored it in only 10 of 16 in the [saved trials](trials.csv).

I also checked the [five highest-lift rules](rules.csv) on 157 listings held out from rule selection. In training, 13 of 21 French restaurants listed Diners Club. In the test split, just one of five did.

## Quick start

From the project root in an activated Python 3.13 virtual environment:

```sh
python -m pip install -r requirements.txt
python -B run.py
```

The data is included. After installation, the notebook runs offline in a fresh kernel and checks its results against the saved CSVs. Timings and memory peaks can vary.
