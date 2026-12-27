# Comparative Analysis of Frequent Itemset Mining Algorithms

**Semester Project · CS478 Design and Analysis of Algorithms**

A restaurant directory can tell us which cuisines and payment methods often appear together. The hard part is finding those combinations without checking every possibility. Just 20 tags give more than a million possible groups.

I compared four ways to find frequent groups in [restaurant listings](https://doi.org/10.24432/C5DP41) and [chess positions](https://doi.org/10.24432/C5DK5C). I checked that they found the same groups before comparing speed and memory use.

## How the algorithms work

A combination can’t occur more often than any of its parts. If just three restaurants list both pizza and takeaway, adding a third tag can’t bring that number up to six.

Apriori uses that rule to discard combinations before counting them. I tried it with the original order and with the rarest items first. I also implemented SufRecInd, which builds combinations from the end, and Eclat, which finds shared items by intersecting lists of matching rows.

![An 11-visit example. The guide and map never occur together, so the three-item combination can be skipped.](pruning.svg)

In the [notebook example](study.ipynb), each column is one visit to a ticket desk. Reading down the [itemset diagram](https://www.cs.rpi.edu/~zaki/PaperDir/TKDE00.pdf), each step adds one item. Nobody took both a guide and a map, so there’s no need to count how many also took a pass.

## The order of the tags mattered

In 522 listings, I looked for groups that appeared at least six times. Apriori proposed **1,457 joins** when it started with payment methods, but only **727** when it started with the rarest tags. After ruling out groups with rare subsets, both orders counted 726 candidates and found the same 299 frequent groups.

![How many combinations each algorithm tried and ruled out](joins.png)

On chess positions, starting with rare items also saved work, but it was faster in only 10 of 16 tests.

I also checked whether the strongest restaurant patterns held up on 157 other listings. Diners Club appeared in 13 of 21 French restaurants in the first group but only one of five in the second. Finding a pattern quickly doesn’t tell us how well it will hold up in new data.

[Notebook](study.ipynb) · [Run the comparison](METHODS.md) · [Timings](trials.csv) · [Rules](rules.csv) · [Data](CREDITS.md)
