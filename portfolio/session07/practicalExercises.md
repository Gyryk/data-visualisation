---
id: litvis

narrative-schemas:
  - ../../lectures/narrative-schemas/teaching.yml

elm:
  dependencies:
    gicentre/elm-vegalite: latest
    gicentre/tidy: latest
---

@import "../../lectures/css/datavis.less"

```elm {l=hidden}
import Tidy exposing (..)
import VegaLite exposing (..)
```

<!-- Everything above this line should probably be left untouched. -->

# Session 7: Practical Exercises

{(task|}

Use this document as a place to add your answers to the week's practical exercises.

{|task)}

## 1. Juxtaposition vs Superposition vs Direct Encoding

| Research Question | J, S or D? | Rationale |
| --- | --- | --- |
| How do monthly rainfall patterns compare in Sheffield and Manchester? | **J** | Two cities have different absolute rainfall values, and a direct side-by-side comparison is likely to make month-by-month differences easier to read than a dual axis, which could encourage misleading correspondence. Use aligned line or bar charts with the same monthly scale and independent city labels. |
| In which age cohorts have covid cases changed the most over time? | **D** | The main task is to show change, not the absolute number of cases. Calculate the difference or percentage change for each cohort relative to a chosen baseline or time period, then encode that result directly with position or colour. |
| How do numbers of goals scored over 5 decades vary between football teams? | **J** | Team trends are easier to inspect in a small-multiple layout, especially if team totals differ substantially. Using a common temporal scale and, if appropriate, a common y-scale preserves both within-team trend and between-team magnitude comparisons. |
| To what extent does penguin morphology vary by island? | **J** | A scatterplot matrix or faceted scatterplots can compare morphology fields while retaining island as a colour or facet. If the task were specifically to display the difference between two measurements, superposition could help, but the island comparison benefits from linked, spatially separate views. |

**Note:** Superposition is most useful where values share a common scale and the key task is comparison within the same position. A dual axis should be avoided when independent scales could be mistaken for direct equivalence.

## 2. Parallel Coordinates Plots

- **Positive correlation:** two adjacent variables trend in the same direction between their axes. For example, low values are at the lower end of both axes and high values at the upper end, producing many parallel or nearly parallel lines.
- **Negative correlation:** values occupy opposite ends of adjacent axes, so low-to-high patterns on one axis become high-to-low patterns on the next. This produces a dense set of lines crossing between the two axes.
- **Crossing lines:** crossing alone does not prove that an individual has unusual behaviour or that a pair is negatively correlated. It means that the ordering of at least two observations changes between adjacent variables. Interpretation depends on whether the crossing pattern is systematic or random and on the colour/category of the lines.
- **Parallel coordinates vs scatterplot matrix:** parallel coordinates are compact and can show relationships among many variables more efficiently. However, only adjacent pairs are easy to compare, line crossings can create clutter, and values require more learned interpretation. A scatterplot matrix shows pairwise relationships directly and is better for detecting correlation shape and outliers, but uses substantially more space and becomes unwieldy with many variables.

## 3. Layout in my Formula 1 datavis project

### Comparison tasks

- Compare each driver with their teammate in eligible races and qualifying sessions.
- Compare drivers' race, qualifying and consistency measures over their careers.
- Assess how rankings change when users alter the weighting of different performance measures.

### Position within individual charts

- Use a common time axis for career trajectories.
- Position drivers according to a performance metric, rather than relying only on colour or text, for ranking and direct comparison.
- Use shared scales where absolute comparison matters and clearly independent scales only where the task is relative change.

### View arrangement

- **Superposition:** show a driver's race and qualifying indices on one time axis where dual independent scales are justified and clearly labelled, or layer teammate averages over individual trajectories for contextual comparison.
- **Juxtaposition:** use small multiples for teammate comparisons and for race, qualifying and consistency rankings. Use aligned axes so career periods and seasons remain comparable.
- **Direct encoding:** calculate and encode a teammate gap or weighted performance index directly, rather than asking users to subtract two complicated visual values mentally.
- An interactive dashboard can combine a driver selection view, a career-trend view and a weighted-ranking view. Cross-view highlighting should preserve context without removing the ability to compare alternatives.
