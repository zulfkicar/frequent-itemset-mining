# Comparative Analysis of Frequent Itemset Mining Algorithms

**Semester Project · CS478 Design and Analysis of Algorithms**

A restaurant directory lists cuisines, payment methods and other features. To find combinations that occur in at least six restaurants, we could list every possible combination and count its occurrences. With just 20 features that would mean checking 1,048,575 nonempty subsets.

I implemented three algorithms for finding frequent itemsets and tested two ways of ordering the items in Apriori. Changing that order almost halved the number of joins Apriori tried on the restaurant data. It did not change the number of candidates that needed counting.

[Notebook](study.ipynb) · [Code and experiments](METHODS.md) · [Timings](trials.csv)

## Ruling out a combination without counting it

If only three restaurants offer both pizza and takeaway, at most three can offer pizza, takeaway **and** card payment. Adding another requirement can only keep the count the same or reduce it. Apriori uses this property to rule out entire groups of candidates.

![An 11-visit example. The guide and map never occur together, so the three-item combination can be skipped.](pruning.svg)

In the [notebook example](study.ipynb), each column is one visit to a ticket desk. Reading down the [itemset diagram](https://www.cs.rpi.edu/~zaki/PaperDir/TKDE00.pdf), each step adds one item. Nobody took both a guide and a map, so there’s no need to count how many also took a pass.

## Comparing the algorithms

- **Apriori** joins frequent sets of the same size to propose larger ones. I ran it in the original item order and again with the rarest items first.
- **SufRecInd** builds combinations from their suffixes.
- **Eclat** stores the rows containing each item and intersects these lists to count shared occurrences.

I first checked that the algorithms returned the same itemsets and counts. Then I compared their work and runtime on [restaurant listings](https://doi.org/10.24432/C5DP41), [chess positions](https://doi.org/10.24432/C5DK5C) and two synthetic datasets.

## Why item order mattered

For 522 restaurant listings and a minimum count of six, I recorded how many candidates made it through each step.

| Apriori step | Payment methods first | Rarest items first |
|---|---:|---:|
| Joins proposed | 1,457 | 727 |
| Candidates counted after pruning | 726 | 726 |
| Frequent itemsets found | 299 | 299 |

![Joins attempted and combinations ruled out before counting](joins.png)

The original order produced 730 extra proposals, all of which Apriori could reject before counting. Both orders still had to count the same 726 candidates. On chess positions, starting with rare items reduced the work but was faster in only 10 of 16 tests.

I also checked the [association rules](rules.csv) on 157 other listings. Diners Club appeared in 13 of 21 French restaurants in the first group and just one of five in the second. This was a useful reminder that an exact count in one sample can be a poor estimate for another.

[Data sources](CREDITS.md)
