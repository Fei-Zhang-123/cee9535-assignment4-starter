# Data card: gridded product

| Field | Entry |
|---|---|
| Dataset name and version | ERA5 hourly time-series data on single levels from 1940 to present; fifth-generation ECMWF atmospheric reanalysis, final ERA5 release. |
| Provider and citation (with DOI) | European Centre for Medium-Range Weather Forecasts (ECMWF); Copernicus Climate Change Service (C3S), Climate Data Store (CDS). https://doi.org/10.24381/1cf1ad76 |
| Variables, units as stated in the metadata | 2m temperature (t2m), Kelvin (K), confirmed by the official ERA5 product documentation and the metadata of an independently retrieved NetCDF file. |
| Spatial coverage and resolution; the point or box retrieved | Global coverage, 0.25° × 0.25° grid. Requested location: 46.4833° N, 84.5094° W (Sault Ste. Marie A). Returned grid point: 46.5000° N, 84.5000° W. |
| Temporal coverage and step; the period retrieved | 1940 to present, hourly. Retrieved period: 1981-01-01 to 2011-01-01 inclusive. Analysis period: 1981-01-01 to 2010-12-31. One additional day was retrieved for climatological-day alignment. |
| Access route (API, client and client version) | Copernicus Climate Data Store API (https://cds.climate.copernicus.eu/api), using the Python cdsapi client, version 0.7.7. Retrieval is implemented in src/fetch_data.py. Authentication is configured locally in ~/.cdsapirc. |
| Exact query | Dataset: reanalysis-era5-single-levels-timeseries; variable: 2m_temperature; latitude: 46.4833; longitude: -84.5094; date: 1981-01-01/2011-01-01; data_format: csv. The returned CSV is packaged in a ZIP archive. |
| Date and time of the request (UTC) | Retrieval completed on 2026-12-02 at 03:13:57 UTC, as recorded in data/raw/REQUESTS.jsonl. |
| Licence, linked, with attribution and redistribution conditions | Creative Commons Attribution (CC BY). https://creativecommons.org/licenses/by/4.0/. Redistribution and adaptation are permitted with appropriate attribution, a link to the licence, and an indication of any changes. Contains modified Copernicus Climate Change Service information 2026. |
| Known limitations the provider states | ERA5 is a model-based reanalysis combining observations and numerical modelling. Its finite spatial resolution and nearest-grid-point extraction may not fully represent local station conditions, terrain and extreme temperatures. |
| Conversions applied after retrieval | Temperature converted from Kelvin to Celsius by subtracting 273.15. Hourly values were grouped into assumed climatological days from 07:00 UTC to 06:00 UTC the following day. Daily mean temperature was approximated as (Tmax + Tmin)/2 using hourly extrema. Only days with 24 valid hourly records were retained. |
| Retrieval checks performed | 262,992 hourly records retrieved, matching the expected count. No missing temperatures or duplicate timestamps were detected. The returned grid coordinates were verified as 46.5° N and 84.5° W. Temperature units were confirmed as Kelvin using NetCDF metadata. An independent retrieval from the ERA5 hourly single-levels dataset at 2000-01-01 12:00 UTC returned 272.78772 K, matching the original time-series value. All 10,957 daily records in 1981-2010 were valid after aggregation. |
| SHA256 checksum | 1d9dedfbf5537d24258a7c82068a3c388c51efe54b154f4826904b0a5de8f529 |

## Observed series used for the comparison
| Field | Entry |
|---|---|
| Station or gauge identifier and name | SAULT STE MARIE A, Ontario, Canada; Climate ID: 6057592; WMO ID: 71260. Latitude: 46.4833° N; longitude: 84.5094° W; elevation: 192 m. |
| Provider and licence | Environment and Climate Change Canada (ECCC), MSC GeoMet Climate - Daily Observations (https://api.weather.gc.ca/collections/climate-daily). Open Government Licence - Canada (https://open.canada.ca/en/open-government-licence-canada) and ECCC Data Servers End-use Licence (https://eccc-msc.github.io/open-data/licence/readme_en/). Redistribution is permitted with source attribution. |
| Period and completeness | 1981-01-01 to 2010-12-31. All 10,957 expected daily records were retrieved, with no missing mean temperatures or non-empty quality flags. All 30 years satisfied the 90% completeness criterion, giving 100% daily data completeness. |
| Distance and elevation difference from the gridded point or basin | Approximately 1.99 km between the ECCC station and the returned ERA5 grid point. Station elevation: 192 m. ERA5 surface geopotential: 2087.45947 m²/s², corresponding to a geopotential height of 212.86 m using g = 9.80665 m/s². The ERA5 grid point is approximately 20.86 m higher than the station. |
| Variables and units | Daily mean temperature (MEAN_TEMPERATURE), degrees Celsius (°C), and MEAN_TEMPERATURE_FLAG. |
| Access route | MSC GeoMet OGC API, climate-daily collection, accessed using Python urllib.request. |
| Exact query | CLIMATE_IDENTIFIER=6057592; datetime=1981-01-01/2010-12-31; properties=LOCAL_DATE,MEAN_TEMPERATURE,MEAN_TEMPERATURE_FLAG; sortby=LOCAL_DATE; limit=1000; offset-based pagination. |
| SHA256 checksum | a9c21961c48a740806d0e778b8c0e1d462b06d81776ec8228272e382d8c0a712 |
| Date and time of retrieval (UTC) | 2026-12-02 at 03:34:21 UTC, as recorded in data/raw/REQUESTS.jsonl. |
| Retrieval checks performed | All 10,957 expected daily records were retrieved, with no missing temperatures or duplicate dates. Calculated monthly mean temperatures agreed with the official ECCC 1981-2010 Canadian Climate Normals to one decimal place. |

## Independent ERA5 verification

Dataset: ERA5 hourly data on single levels from 1940 to present.
Access route: Copernicus Climate Data Store.
Variables: 2m temperature and geopotential.
Date and time: 2000-01-01, 12:00 UTC.
Bounding box: North 46.75, West -84.75, South 46.25, East -84.25.
Format: NetCDF.
The central grid point (46.5° N, 84.5° W) was extracted to verify the temperature value and estimate the ERA5 grid elevation.
Retrieval date: 2026-12-02.