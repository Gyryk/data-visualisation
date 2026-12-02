---
id: litvis
follows: teammate_data
---

@import "../../lectures/css/datavis.less"

# Formula 1 teammate comparisons, 1996–2025

{(whoami|} Girik Agrawalla · IN3030 Data Visualization · girik.agrawalla@city.ac.uk {|whoami)}

<!-- Write your introduction and research questions here. -->

| Data coverage | Included observations |
| --- | --- |
| Grand Prix races | 3,494 teammate pairs where both cars finished, including lapped finishers. Sprints excluded. |
| Grand Prix qualifying | 4,915 teammate pairs with valid qualifying results. Coverage is partial in 1996–2002. |
| Career window | 1996–2025. Age is measured on race day. Prior starts include races before 1996. |

```elm {l=hidden}
driverControl key =
    param key
        [ paValue (str "Lewis Hamilton")
        , paBind (ipSelect [ inName "Driver ", inOptions driverNames ])
        ]


slider key label initial low high =
    param key
        [ paValue (num initial)
        , paBind (ipRange [ inName (label ++ " "), inMin low, inMax high, inStep 1 ])
        ]


fractionScale =
    pScale [ scDomain (doNums [ 0, 1 ]) ]


fractionAxis =
    pAxis [ axFormat ".0%", axValues (nums [ 0, 0.25, 0.5, 0.75, 1 ]) ]


parity channel =
    asSpec
        [ dataFromRows [] []
        , encoding (position channel [ pDatum (num 0.5), pQuant ] [])
        , rule [ maColor "#48565f", maStrokeDash [ 4, 4 ] ]
        ]
```

## Season results against each teammate

```elm {v interactive}
seasonBars : Spec
seasonBars =
    let
        controls =
            params
                << driverControl "barDriver"
                << param "measure"
                    [ paValue (str "Race head-to-head")
                    , paBind (ipSelect [ inName "Measure ", inOptions [ "Race head-to-head", "Qualifying head-to-head", "Eligible points share" ] ])
                    ]

        prepare =
            transform
                << filter (fiExpr "datum.driver === barDriver")
                << aggregate
                    [ opAs opSum "race_ahead" "raceWins", opAs opValid "race_ahead" "races"
                    , opAs opSum "qualifying_ahead" "qualiWins", opAs opValid "qualifying_ahead" "sessions"
                    , opAs opSum "points" "ownPoints", opAs opSum "teammate_points" "otherPoints"
                    ]
                    [ "season", "team", "teammate" ]
                << calculateAs "measure === 'Race head-to-head' ? datum.races : measure === 'Qualifying head-to-head' ? datum.sessions : datum.ownPoints + datum.otherPoints" "denominator"
                << filter (fiExpr "datum.denominator > 0")
                << calculateAs "(measure === 'Race head-to-head' ? datum.raceWins : measure === 'Qualifying head-to-head' ? datum.qualiWins : datum.ownPoints) / datum.denominator" "share"
                << calculateAs "datum.season + ' · ' + datum.teammate" "pairing"

        enc =
            encoding
                << position X [ pName "share", pQuant, pTitle "Selected driver's share", fractionScale, fractionAxis ]
                << position Y [ pName "pairing", pOrdinal, pTitle "", pAxis [ axLabelLimit 230 ] ]
                << tooltips
                    [ [ tName "team", tTitle "Constructor" ], [ tName "pairing", tTitle "Season · teammate" ]
                    , [ tName "share", tTitle "Selected share", tFormat ".1%" ]
                    , [ tName "raceWins", tTitle "Races ahead" ], [ tName "races", tTitle "Paired finishes" ]
                    , [ tName "qualiWins", tTitle "Sessions ahead" ], [ tName "sessions", tTitle "Paired qualifying sessions" ]
                    , [ tName "ownPoints", tTitle "Driver points" ], [ tName "otherPoints", tTitle "Teammate points" ]
                    ]
    in
    toVegaLite
        [ width 410, heightStep 22, controls []
        , layer [ asSpec [ observations, prepare [], enc [], bar [ maColor "#216c78" ] ], parity X ]
        ]
```

The dashed line marks an even split. Hover over a bar for the points and session counts. Pairings with a zero denominator have no bar for that measure.

<!-- Write your own comparison here. Check the denominator in the tooltip. -->

## Race head-to-head through a career

```elm {v interactive}
careerTrend : Spec
careerTrend =
    let
        controls =
            params
                << driverControl "trendDriver"
                << param "timeline"
                    [ paValue (str "Career by season")
                    , paBind (ipSelect [ inName "Time axis ", inOptions [ "Career by season", "Age in years", "Prior starts (bands of 20)", "Rounds within season" ] ])
                    ]
                << slider "selectedYear" "Season for rounds view" 2025 1996 2025

        prepare =
            transform
                << filter (fiExpr "datum.driver === trendDriver && isValid(datum.race_ahead)")
                << filter (fiExpr "timeline !== 'Rounds within season' || datum.season === selectedYear")
                << calculateAs "timeline === 'Career by season' ? datum.season : timeline === 'Age in years' ? datum.age : timeline === 'Rounds within season' ? datum.round : 20 * floor(datum.prior_starts / 20)" "step"
                << aggregate
                    [ opAs opSum "race_ahead" "wins", opAs opCount "" "races"
                    , opAs opMin "season" "firstSeason", opAs opMax "season" "lastSeason"
                    ]
                    [ "step" ]
                << window
                    [ ( [ wiAggregateOp opSum, wiField "wins" ], "runningWins" )
                    , ( [ wiAggregateOp opSum, wiField "races" ], "runningRaces" )
                    ]
                    [ wiSort [ wiAscending "step" ], wiFrame Nothing (Just 0) ]
                << calculateAs "timeline === 'Rounds within season' ? datum.runningRaces : datum.races" "sample"
                << calculateAs "timeline === 'Rounds within season' ? datum.runningWins : datum.wins" "ahead"
                << calculateAs "datum.ahead / datum.sample" "share"

        enc =
            encoding
                << position X [ pName "step", pQuant, pTitle "Selected time axis", pScale [ scZero False ], pAxis [ axFormat "d", axTickMinStep 1 ] ]
                << position Y [ pName "share", pQuant, pTitle "Share of paired finishes ahead", fractionScale, fractionAxis ]
                << tooltips
                    [ [ tName "step", tTitle "Time axis value", tFormat "d" ], [ tName "share", tTitle "Share ahead", tFormat ".1%" ]
                    , [ tName "ahead", tTitle "Finishes ahead" ], [ tName "sample", tTitle "Paired finishes" ]
                    , [ tName "firstSeason", tTitle "From season", tFormat "d" ], [ tName "lastSeason", tTitle "Through season", tFormat "d" ]
                    ]
    in
    toVegaLite
        [ width 510, height 225, controls []
        , layer
            [ parity Y
            , asSpec [ observations, prepare [], enc [], line [ maColor "#216c78", maPoint (pmMarker [ maFilled True, maSize 48 ]) ] ]
            ]
        ]
```

Each dot summarises the paired finishes at the selected age, season or experience level. An experience value of 20 covers 20–39 prior Grand Prix starts. In the rounds view, each dot shows the season-to-date share through that round. Choose a season in which the driver raced. Missing rounds have no dot.

<!-- Write your own interpretation of the trend and its limits here. -->

## Rankings under different weights

```elm {v interactive}
weightedRanking : Spec
weightedRanking =
    let
        controls =
            params
                << slider "raceWeight" "Race weight" 1 0 10
                << slider "qualWeight" "Qualifying weight" 1 0 10
                << slider "consWeight" "Consistency weight" 1 0 10
                << slider "minSample" "Minimum paired races and qualifying sessions" 10 1 50

        prepare =
            transform
                << aggregate
                    [ opAs opSum "race_ahead" "raceWins", opAs opValid "race_ahead" "races"
                    , opAs opSum "qualifying_ahead" "qualiWins", opAs opValid "qualifying_ahead" "sessions"
                    , opAs opSum "consistent" "consistentFinishes"
                    ]
                    [ "driver" ]
                << filter (fiExpr "datum.races >= minSample && datum.sessions >= minSample && raceWeight + qualWeight + consWeight > 0")
                << calculateAs "datum.raceWins / datum.races" "raceRate"
                << calculateAs "datum.qualiWins / datum.sessions" "qualiRate"
                << calculateAs "datum.consistentFinishes / datum.races" "consistency"
                << calculateAs "(raceWeight * datum.raceRate + qualWeight * datum.qualiRate + consWeight * datum.consistency) / (raceWeight + qualWeight + consWeight)" "score"
                << window [ ( [ wiOp woRank ], "rank" ) ] [ wiSort [ wiDescending "score" ] ]
                << filter (fiExpr "datum.rank <= 15")

        enc =
            encoding
                << position X [ pName "score", pQuant, pTitle "Weighted share", fractionScale, fractionAxis ]
                << position Y [ pName "driver", pOrdinal, pTitle "", pSort [ soByField "score" opMax, soDescending ], pAxis [ axLabelLimit 170 ] ]
                << tooltips
                    [ [ tName "driver", tTitle "Driver" ], [ tName "rank", tTitle "Rank" ], [ tName "score", tTitle "Weighted share", tFormat ".1%" ]
                    , [ tName "raceRate", tTitle "Race head-to-head", tFormat ".1%" ], [ tName "races", tTitle "Paired races" ]
                    , [ tName "qualiRate", tTitle "Qualifying head-to-head", tFormat ".1%" ], [ tName "sessions", tTitle "Paired qualifying sessions" ]
                    , [ tName "consistency", tTitle "Ahead or one place behind", tFormat ".1%" ]
                    ]
    in
    toVegaLite [ width 420, heightStep 22, observations, controls [], prepare [], enc [], bar [ maColor "#364d70" ] ]
```

The chart shows the first 15 ranks, including ties. Consistency is the share of paired finishes where the driver finished ahead of the teammate or one place behind. Each rate is weighted and the sum is divided by the total weight. Set at least one weight above zero. The minimum sample applies to race and qualifying counts separately.

<!-- Write your own findings from changing the weights, then your conclusion. -->

{(references|}

Jolpica-F1 historical race, qualifying and driver records. The local data were generated by `prepare_data.py` from the public CSV database dump. [Jolpica database documentation](https://github.com/jolpica/jolpica-f1/blob/main/docs/database_dumps.md)

{|references)}
