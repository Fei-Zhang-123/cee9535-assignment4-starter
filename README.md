# CEE 9535 Assignment 4: ERA5 and ECCC Temperature Comparison

This repository evaluates ERA5 daily mean temperature against ECCC station observations at Sault Ste. Marie A, Ontario, Canada, for the period 1981-2010.

The analysis includes data quality checks, unit conversion, temporal alignment, daily temperature comparison, mean bias, year-block bootstrap confidence intervals, Pearson correlation, RMSE and the monthly seasonal cycle.

The results provide evidence for assessing the suitability of ERA5 temperature data for regional hydroclimate studies, particularly spring snowmelt and streamflow timing in the Goulais River basin.

The workflow is adapted from the instructor's CEE 9535 Assignment 4 starter repository. All analysis inputs are stored in data/raw/, allowing the analysis to run offline.

## 0. Clone the repository

    git clone https://github.com/Fei-Zhang-123/cee9535-assignment4-starter.git
    cd cee9535-assignment4-starter
    git checkout v1.0

Alternatively, clone the repository using GitHub Desktop and select the v1.0 tag.

## 1. Install (once)

Python 3.12 is recommended.

Create and activate the environment using Conda:

    conda env create -f environment.yml
    conda activate a4

Alternatively, install the required packages in a Python 3.12 environment:

    python -m pip install -r requirements.txt


## 2. Run

From the repository root directory, run:

    python src/analysis.py

Alternatively:

    bash run.sh

On Windows:

    run.bat

The analysis reads the committed input files in data/raw/ and requires no internet connection, external account or API credentials.

Data retrieval is separate and optional:

    python src/fetch_data.py

ERA5 retrieval requires a free CDS account, acceptance of the dataset licence and a locally configured ~/.cdsapirc file. ECCC retrieval does not require authentication.

The ERA5 input has a .csv filename but is internally a ZIP archive. The analysis script handles this format automatically.

## 3. What comes out, and how long it takes

- figures/compare.png: daily temperature time series and a scatter plot with a 1:1 reference line.
- figures/seasonal_cycle.png: monthly mean temperature seasonal cycle for ERA5 and ECCC.
- results/compare_table.csv: common years, common days, mean temperatures, bias, 95% bootstrap confidence interval, Pearson correlation and RMSE.
- results/seasonal_cycle.csv: monthly mean temperatures and monthly biases.

The bootstrap uses 2,000 year-block resamples with a fixed random seed of 9535.
The expected analysis covers 30 eligible years and 10,957 paired daily temperature records.
Runtime: approximately 3-4 seconds on a MacBook Air with Python 3.12.16, with an initial run taking approximately 27 seconds. Data retrieval and environment installation are excluded.
Clean-clone test: successfully completed on December 2, 2026, using a MacBook Air with Python 3.12.16. The environment was recreated from environment.yml. The first execution of bash run.sh completed in 44.204 seconds, and all automated checks passed.

## 4. Data and licences

### ERA5

File: data/raw/era5_temperature_46.48_-84.51_1981_2011.csv

ERA5 hourly time-series data on single levels from 1940 to present, provided by ECMWF through the Copernicus Climate Change Service.

DOI: https://doi.org/10.24381/1cf1ad76

Licence: Creative Commons Attribution (CC BY 4.0).
https://creativecommons.org/licenses/by/4.0/

Contains modified Copernicus Climate Change Service information 2026.

### ECCC

File: data/raw/eccc_daily_6057592_1981_2010.csv

Environment and Climate Change Canada, MSC GeoMet daily climate observations, SAULT STE MARIE A, Climate ID 6057592.

Licence: Open Government Licence - Canada.
https://open.canada.ca/en/open-government-licence-canada

### Data redistribution and provenance

Both primary input datasets are redistributed with attribution to their providers. The original downloaded files are retained without manual modification.

Retrieval parameters, timestamps and SHA256 checksums are recorded in data/raw/REQUESTS.jsonl.

See DATA_CARD.md for detailed data provenance, retrieval checks, licence conditions and data limitations.

API credentials are stored outside the repository and are not redistributed.

### Checksum verification

Run the following command from the repository root to verify the SHA256 checksums of the primary input files:

    python -c "import hashlib, pathlib; [print(p.name, hashlib.sha256(p.read_bytes()).hexdigest()) for p in pathlib.Path('data/raw').glob('*1981_*.csv')]"

Compare the printed checksums with those recorded in DATA_CARD.md and data/raw/REQUESTS.jsonl.

## 5. Cite

See CITATION.cff for citation information.

The code is licensed under the MIT License.

The original repository structure and statistical functions are adapted from the instructor's CEE 9535 Assignment 4 starter repository:

https://github.com/Western-HydroClimEX/cee9535-assignment4-starter

Data sources and their respective citations and licences are documented in DATA_CARD.md.
