Formula 1 Race Winner Prediction

This project is an end-to-end machine learning system that predicts pre-race winning probabilities for Formula 1 races using historical race data, qualifying and sprint results, constructor and driver form, and weather context.
The focus is on realistic probability estimation before a race, not deterministic outcome prediction or post-race fitting.

Project Overview

The system supports two prediction modes:
Past / scheduled race prediction
Uses real historical data available before the race weekend.

Future race scenario prediction
Allows users to simulate future races by providing assumptions such as grid order and weather conditions. Predictions are conditional on these assumptions.

The core model is XGBoost, trained using chronological splits to avoid data leakage.

Features Used
Driver & Race Context
grid – starting grid position
qualifying_pos
has_sprint, sprint_pos
avg_finish_last_5
avg_finish_at_track

Constructor Performance
constructor_avg_last_5
constructor_win_rate_season

Weather Effects
rain_probability
is_wet_race
wet_driver_skill (driver-specific wet performance)

Model Choice
XGBoost is used because it:
Handles non-linear feature interactions well
Is robust to missing values
Provides interpretable feature importance
Performs consistently better than linear models for this task

Model Performance
Evaluation is performed using chronological splits (future seasons held out).
Metric	Value
Top-1 Accuracy	~0.58
Top-3 Accuracy	~0.83–0.84

These results are strong given the inherent randomness of Formula 1 (strategy, safety cars, reliability, weather).

Prediction Modes
Past / Scheduled Race (Data-Backed)

Predicts outcomes for races present in the dataset.
Flow:
Select year
Select race
Uses real qualifying, sprint, and weather data

Example:
Race selected: Canadian Grand Prix (2025)

Russell     | Mercedes | Grid: 1 | 40.0%
Verstappen  | Red Bull | Grid: 2 | 24.7%
Piastri     | McLaren  | Grid: 3 | 15.0%

Future Race (Scenario-Based)
Predicts races not yet run using user-provided assumptions.
User inputs:
Circuit
Grid positions (P1 → P10)
Weather assumption (dry / wet)

Model behavior:
Uses most recent driver and constructor form
Restricts predictions to active drivers only
Applies probability calibration to avoid overconfidence

Example input:
Verstappen, Norris, Russell, Piastri, Leclerc, Hamilton, Alonso, Sainz, Antonelli, Perez

Example output:

Verstappen | Red Bull | Grid: 1 | ~45%
Norris     | McLaren  | Grid: 2 | ~23%
Russell   | Mercedes | Grid: 3 | ~15%


These predictions are conditional on the supplied assumptions.

Probability Calibration
Future scenarios can appear overly “clean” to the model, leading to inflated confidence.

To address this:
Temperature scaling is applied in future mode
Ranking is preserved
Confidence is made more realistic

Data Sources
Ergast F1 Dataset – historical race, driver, constructor, and circuit data
Meteostat – historical weather data (precipitation)

Raw data files are not included in this repository.

How to Run
1. Install dependencies
pip install -r requirements.txt

Python 3.9–3.10 is recommended.

2. Download raw data
Download the Ergast CSV dataset from:

https://ergast.com/mrd/

Place the following files into data/raw/:
results.csv
races.csv
qualifying.csv
sprint_results.csv
drivers.csv
constructors.csv
circuits.csv

3. Build weather dataset (required once)
python src/data/run_weather_build.py

This generates the processed weather table in data/processed/.

4. Run the project
python main.py

Follow the CLI prompts to choose prediction mode and inputs.

Limitations
No live telemetry or free-practice data
No automatic handling of future driver transfers
Assumes similar circuit characteristics year-to-year
Predictions are probabilistic, not deterministic

Final Note

This project is not intended to be “perfectly right.”
It aims to be reasonably useful under uncertainty, reflecting how real-world sports prediction systems are built and evaluated.