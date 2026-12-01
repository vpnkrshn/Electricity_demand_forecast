# Project Brief v3

*Write this before touching the data. Keep it to one page. Rewrite it if the question changes, and log the change in DECISIONS.md.*

## Stakeholder
- Head of Day-Ahead Planning, grid operator (Texas) 

## The decision
- The required amount of backup generation on an hourly basis for the following day.

## The question
-  Predict tomorrow’s hourly demand, with an 80% prediction interval for each hour


## Success metric
We will use MSSE to verify the metric of accuracy of prediction.Baselines:
- same hour last week and
- EIA 930 forecast. 
Squared errors weight large misses more heavily than MAE does. A 10 GW miss becomes 100 GW² under MSSE, which is 100× a 1 GW miss, compared with only 10× under MAE. This means the metric punishes models that miss heatwave peaks, when demand spikes.
- Interval coverage: share of actual hours that fall inside the 80% range. Target: about 80%.


## Why getting it wrong is costly
- Underestimation and overestimation cost money. Underestimate and last minute emergency pricing comes in and risk shortages. This is the more costly error.
- Overestimate and it wastes booking costs. This is less costly.

## Scope
- **In:** ERCOT, hourly demand; weather: temperature, humidity, rain, wind; 2020–2025 train, 2026 test.
- **Out:** electricity generation, prices, other regions, forecasts beyond next day.

## Data
- EIA-930 hourly demand (public domain)
- Open-Meteo historical weather (CC BY 4.0)

## Deliverable
- The team gets an html file with an interactive graph that shows an approximate range of demand per hour and danger hours they need to be wary of.

