# Comparative Analysis of Frequent Itemset Mining Algorithms

**Semester Project · CS478 Design and Analysis of Algorithms**

## Introduction

Frequent itemset mining identifies groups of items that occur together in a specified proportion of records. In a restaurant directory, the items might be cuisine labels and accepted payment methods. The computational challenge is that the number of possible combinations grows exponentially: even 20 distinct tags produce more than a million nonempty subsets.

I compared four approaches to finding frequent itemsets on restaurant listings and chess positions. The study measures how item ordering and the method used to count occurrences affect the number of candidate combinations, execution time and memory use. I checked that the algorithms returned the same frequent itemsets before comparing their performance.

In the restaurant experiment, each of 522 [listings](https://doi.org/10.24432/C5DP41) formed a set of tags. At a minimum support of 1%, a combination had to occur in at least six listings to qualify.

[Open the notebook](study.ipynb) · [Run the experiments](METHODS.md) · [Data credits](CREDITS.md)

## Effect of item ordering on Apriori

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
