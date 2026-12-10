# Is heart disease associated with a lower maximum heart rate?

STA 556 Final Project:
Lukas Lowe

## Question

Among patients in the Cleveland Clinic heart disease data, do patients with angiographically confirmed heart disease reach a lower maximum heart rate during exercise testing than patients without it, and how large and how uncertain is that difference?

**Main finding:** In this sample, patients with angiographically diagnosed heart disease reached a lower maximum heart rate during exercise testing than patients without it. The mean difference was 19.1 bpm lower (95% bootstrap interval −23.9 to −14.3 bpm). After adjusting for age and sex, it was 16.1 bpm lower (−20.9 to −11.4 bpm). 

## Data

- **Source:** UCI Machine Learning Repository, Heart Disease dataset, Cleveland file. Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). *Heart Disease* [Dataset]. https://doi.org/10.24432/C52P4X. 
- **Unit of observation:** one patient (303 rows).
- **Key variables:** `thalach` (maximum heart rate achieved, bpm), `num` (angiographic disease status 0 to 4, recoded to a 0/1 `disease` variable), `age`, `sex`.

## How to run

1. Clone the repository and open the **repository root** as the workspace folder.
2. Install the dependencies: `python -m pip install -r requirements.txt`
3. Open `notebooks/notebook.ipynb` and choose Restart and Run All. It runs from top to bottom and writes the processed data and figures.

All paths are relative to the repository root.

## Data workflow

Raw file, then `load_raw()` (the `?` entries become missing values), then `clean_cleveland()` (creates the 0/1 `disease` variable and labels `sex`, `exang`, `cp`), then `validate_data()`, then `data/processed/cleveland_clean.csv`.

Only `ca` (4 values) and `thal` (2 values) have missing data . Neither is used in the analysis, so no rows are dropped and nothing is imputed. There are no joins or reshaping steps because the project uses a single file.

## Method

The main method is a bootstrap: patients in each group are resampled with replacement 10,000 times, and the difference in mean maximum heart rate is recomputed each time. The spread of those differences gives the standard error and a 95% percentile interval. As a sensitivity analysis, a least-squares model estimates the difference after adjusting for age and sex, with uncertainty again from a bootstrap over patients. Robustness checks cover Monte Carlo stability, bootstrap vs analytical standard error, and the effect of missing data.

## Results
<img src="figures/difference_in_max_hr.png" width="800" alt="Max heart rate by disease status">
Figure: bootstrap distribution of the difference in mean max heart rate (A) and unadjusted vs adjusted estimates (B).

## Limitations

- **Sample:** One clinic, data from the 1980s, 303 patients, and patients who were referred for angiography. The results may not describe other populations, and the bootstrap cannot correct for who was sampled.
- **Observational data:** The results are associations. They do not show that disease causes a different maximum heart rate.
- **Outcome coding:** Binarizing `num` discards information about disease severity.
- **Model assumptions:** The adjusted model assumes a linear effect of age and the same disease difference for every age and sex. These assumptions were not testing further.
- **Missing data:** Six patients have missing `ca` or `thal`. These variables are not used in the analysis, so nothing was dropped or imputed. Excluding them only drops the estimate by around 0.4 BPM.
