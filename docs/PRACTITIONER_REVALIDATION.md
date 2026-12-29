# Second blinded review of V2 recommendations

The staffing manager who helped define the model assessed 40 unique pairs. The two sides used blind codes and concealed method names and objective scores. Each pair included the team recommended by the expert-driven GA (G) under the V2 scoring rules. The other side came from one of three sources. [All responses](../data/v2/paired_review/judgments.csv) are available. None contained a written explanation.

| Alternative | Clear G | Slight G | No meaningful preference | Slight alternative | Clear alternative | Both explicitly acceptable |
|---|---:|---:|---:|---:|---:|---:|
| Retained LLM response | 1 | 7 | 3 | 4 | 1 | 14/16 |
| Historical team | 0 | 3 | 2 | 4 | 3 | 9/12 |
| Uniform GA | 2 | 2 | 6 | 0 | 2 | 8/12 |
| Total | 3 | 12 | 11 | 8 | 6 | 31/40 |

Both slight preferences and no meaningful preference explicitly accept both teams. A clear preference leaves the other team's acceptability unspecified. G was preferred in 8, 3 and 4 comparisons, respectively. The corresponding alternative counts were 5, 7 and 2. Six of twelve GA comparisons had no meaningful preference. P11 was an identical-composition control. The two sides of that card cannot be distinguished by roster.

## How the comparison set was formed

- The manager reviewed all 16 retained response-1 LLM teams again. An earlier LLM condition was excluded in full. Four exact matches with historical rosters (P2, P3, P5, P10) occurred in that discarded condition. The earlier omission of these historical cards carried over to keep the second review at 40 comparisons. None of the retained 16 LLM teams exactly matched its historical roster.
- The first review excluded P4, P6, P10 and P14 from the comparison with the uniform GA because both algorithms had selected the same teams in those projects. The second round retained the same 12 projects. Correcting the selection rule changed the uniform GA's recommendation in all 12 cases. The expert-driven GA generated new recommendations using V2. Each GA selected its best valid result among 30 seeds under its own objective, using the lowest seed for an exact tie. We scored the uniform GA's recommendation under V2 only after selection.
- The second review used fresh blind codes and side assignments. It contained no reversed repeats. The 19 excluded LLM cards (16 plus three reversed repeats) belong to the earlier condition. They contribute no observations here.

## Limits of comparisons across rounds

The second instrument introduced graded preferences. The earlier display counted shared projects for all pairs with joint history. The second used pairs with positive collaboration weights on both sides, excluding histories of 14 or more shared projects with zero weight. Displayed totals changed for five unchanged LLM rosters (P1, P4, P10, P15 and P16) and the P1 historical team. The ordering by displayed total reversed in P4 and P15. Removing the five LLM cards leaves 9/11 explicitly accepting both teams, compared with 14/16 overall. The script reproduces that exclusion using the reported list, without inferring causes from the answers.

In the P10 LLM comparison, splitting ESC/POS reduced displayed Could coverage by one on both sides. The difference between the two displayed counts stayed the same. The computational records omitted this item. Its effect on search outcomes is unknown. P10 is outside the paired GA subset.

The manager, projects and some alternatives recur. The two rounds also differ in model rules and presentation. These are formative judgments from one decision maker. They cannot establish a causal improvement, statistical equivalence or a reason for any individual preference. See [reproduction instructions](PAIRED_REVIEW.md) and [LLM provenance](LLM_PROVENANCE.md).
