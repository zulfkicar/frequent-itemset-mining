# Frequent itemset mining

**Semester Project · CS478 Design and Analysis of Algorithms**

How often do restaurants that serve French food also accept Diners Club? A directory can answer that with a single query. Finding **every** combination of cuisines and payment methods that appears regularly is harder: with just 20 possible tags, there are already over a million nonempty combinations to consider.

I treated each of 522 [restaurant listings](https://doi.org/10.24432/C5DP41) as a basket of tags. A combination counted as frequent if it appeared in at least 1% of the listings, or six restaurants. I compared four ways to find those combinations and used chess positions as a second dataset with a very different structure.

[Open the notebook](study.ipynb) · [Run the experiments](METHODS.md) · [Data credits](CREDITS.md)

## Can changing the order of the tags save work?

Apriori builds longer combinations by joining shorter ones that already occur often enough. A proposed combination can be discarded as soon as one of its smaller subsets is known to be too rare. Changing which tags come first changes how many joins the algorithm attempts, even when the final answer is identical.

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
