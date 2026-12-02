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

# Session 8: Practical Exercises

{(task|}

Use this document as a place to add your answers to the week's practical exercises.

{|task)}

## 1. Labelling spatial features

A third `asSpec` layer should contain the centroid data and use the longitude and latitude centroids for the positions. The layer can reuse `tName "FID"` for the text and `maDy` to offset labels from the proportional circles:

```elm
labelEnc =
    encoding
        << position Longitude [ pName "cx" ]
        << position Latitude [ pName "cy" ]
        << text [ tName "FID" ]

labelSpec =
    asSpec
        [ centroidData []
        , labelEnc []
        , textMark [ maDy -8, maFontSize 8, maFill "black" ]
        ]

layer [ backgroundSpec, circleSpec, labelSpec ]
```

For crowded central London, `maDy` alone may not prevent overlap. If the full map is used, move especially crowded labels by a few pixels or provide labels through tooltips rather than permanently showing every name.

## 2. Map Projections

| Task | Projection | Justification |
| --- | --- | --- |
| Global distribution of bad teeth per capita | Equal Earth, rotated to centre roughly on the region of interest or `0 0 0` for a neutral global view | Equal Earth preserves relative area, which prevents a country or continent's apparent importance being exaggerated and is appropriate for comparing per-capita values globally. |
| Arctic ice sheet fluctuation over the last 50 years | Azimuthal Equidistant, `prRotate 0 90 0` | It centres and minimises local distortion around the North Pole, making Arctic distances and locations easier to interpret. |
| Inter-country migration flows | Equal Earth or Natural Earth, with rotation centred on the main origin and destination regions | These are area-preserving or low-distortion global projections for showing broad flow patterns. Flow direction and magnitude may also require curved lines or a proportional symbol rather than a choropleth. |
| Bird migration patterns from the Netherlands to Europe, Asia and Africa | Azimuthal Equidistant, `prRotate 0 52 0` or a conic projection centred on Europe | This keeps the Netherlands near the map centre and limits directional and distance distortion for long routes radiating across Europe and beyond. |
| Crime patterns in the West Midlands | Transverse Mercator with `prRotate 2 0 0`, or identity projection/OSGB if the source already uses national-grid coordinates | These are appropriate for a small British region and minimise distortion locally. |
| Global incidences of Coronavirus | Equal Earth, `prRotate 0 0 0` | Incidence is a global thematic count/rate, so preserving area is important and no single conventional land region should dominate. |
| Major ocean current flows | Orthographic, `prRotate 0 0 0`, or an ocean-centred Equal Earth view | An orthographic view can illustrate a 3D global circulation system, while Equal Earth may be better for comparing flow locations across the entire world. |

### Justification of choices

Projection choice should follow the task. Equal-area projections are useful for choropleths and comparisons of country area; azimuthal projections are useful when distance from a central location matters; and transverse/OSGB projections are appropriate for UK maps. Regional projections should be rotated to place the region of interest near the centre. A pleasing global projection is not necessarily the most analytically appropriate one.

## 3. Global geospatial data challenge

For the F1 project, a geospatial map is not essential because circuits are better understood as point locations and race-to-race performance is temporal rather than inherently geographic. If a map were added to a future version, it could show circuit locations by country and colour or size them by season-specific participation or a driver's race result.

A suitable implementation would:

1. Join a circuit table to country boundary geometry using a common country code or name.
2. Use an Equal Earth projection for a global driver/circuit overview.
3. Represent each circuit as a centroid, with a size encoding for number of appearances and a colour encoding for a selected driver's average finishing position or qualifying result.
4. Add linked filtering by season and constructor so that geographic patterns do not imply causation from location alone.

For a Gapminder-style democracy dataset, an Equal Earth projection with country boundaries and proportional circles for population or case totals would be more appropriate than a choropleth of totals. This preserves country area comparison and avoids using population or democracy indicators as fill colours that would overemphasise large land areas.

## Choropleth totals reflection

Field's warning applies because absolute totals depend on denominator and area. A region with a large population or many observations may appear visually significant simply because it occupies a large area or has a large cell, while a smaller and denser region may be obscured. Totals also tend to correlate with size, so a map can show population distribution more than the phenomenon of interest.

An exception may be justified when the task is specifically to visualize the spatial distribution of an absolute quantity, such as total eligible voters in fixed regions or total emergency demand for operational allocation. Even then, a proportional-symbol or cartogram view may communicate magnitude more honestly, and it should be clearly labelled.
