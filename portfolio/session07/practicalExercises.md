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
| How do monthly rainfall patterns compare in Sheffield and Manchester? | **J** | Use two aligned charts with the same monthly and rainfall scales. This makes month-by-month differences easier to interpret than a potentially misleading dual-axis chart. |
| In which age cohorts have covid cases changed the most over time? | **D** | Encode the change directly, such as the difference or percentage change from a baseline, rather than asking readers to calculate differences from absolute case counts. |
| How do numbers of goals scored over 5 decades vary between football teams? | **J** | Use small multiples with aligned timelines. Independent y-scales can reveal each team's trend, but a common scale is better for comparing absolute goal totals. |
| To what extent does penguin morphology vary by island? | **J** | Faceted scatterplots or a scatterplot matrix can compare morphology fields while retaining island as a colour or facet. |

## 2. Parallel Coordinates Plots

- **Positive correlation:** lines tend to remain parallel across adjacent axes: low values remain low and high values remain high.
- **Negative correlation:** lines fan across the axes: low values on one variable align with high values on the next.
- **Crossing lines:** crossings show changes in the relative ordering of observations; they do not by themselves identify an outlier or prove a negative correlation.
- **Comparison with a scatterplot matrix:** parallel coordinates are more compact and can accommodate more variables, but clutter and interpretation of adjacent pairs become difficult. Scatterplot matrices show pairwise correlations and outliers more directly, but use considerably more space.

## 3. Layout in my Formula 1 datavis project

The main comparisons are between drivers and teammates, between career measures and between alternative rankings.

- Use aligned time axes for career trends and common scales when absolute differences matter.
- Use **superposition** sparingly to compare a driver with a teammate or average, with independent scales clearly labelled.
- Use **juxtaposition** for race, qualifying and consistency measures, arranged as small multiples or aligned rankings.
- Use **direct encoding** for teammate gaps and weighted performance indices, as these are the main quantities users need to compare.
- An interactive dashboard can connect a driver selector, career-trend views and a weighted-ranking view through linked highlighting.
