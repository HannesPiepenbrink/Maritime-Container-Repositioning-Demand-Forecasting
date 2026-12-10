# Maritime-Container-Repositioning-Demand-Forecasting
Improvement of an operational demand forecasting system through statistical forecasting, machine learning and ensemble methods. In collaboration with Hapag-Lloyd AG.

## Project Description

**Context:**<br> 
Empty container repositioning (ECR) in global maritime logistics requires accurate demand forecasts to ensure container availability while minimizing operational costs. Training data 2021-2023, Test data 2024.

**Objective:**<br>
Improve an existing weekly operational demand forecasting system in terms of forecasting accuracy, reliability and economic performance.

**Methodological approach:**<br>
Development and evaluation of gradient-boosted decision tree (GBDT) models incorporating historical demand patterns, temporal features and booked demand information using temporal cross-validation.

**Business-informed optimization:**<br>
Integration of an asymmetric loss function reflecting the different economic consequences of demand under- and overprediction.

**Ensemble forecasting:**<br>
Combination of multiple GBDT models using dynamic, performance-based weighting to leverage complementary predictive capabilities.

**Forecast reliability:**<br>
Residual analysis indicates reduced accuracy risk compared with the existing forecasting system while improving MAE by ~20 percent.

**Economic impact:**<br>
Estimated annual cost reduction of **USD 53 million**, demonstrating the economic potential of business-informed machine learning in operational demand forecasting.



**Data description**<br>
Training Data: 2021-2023, six different global regions, ~200 transport relations
Validation Data: last 30 weeks of 2023
Test Data: 2024

**Data availability and confidentiality**<br>
This project was developed in an industrial context using proprietary operational data provided by Hapag-Lloyd AG. Due to confidentiality requirements, the original datasets, data-derived visualizations and experimental results can not be shared publicly.
