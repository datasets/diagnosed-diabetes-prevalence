<a className="gh-badge" href="https://datahub.io/core/diagnosed-diabetes-prevalence"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

About one US adult in eight, 31 million people, had diagnosed diabetes in 2023, up from one in ten, about 23 million, in 2013. This dataset has the CDC's estimates for more than nine in ten US counties: the share of adults in 2023, and the share and number for each year from 2004 to 2013.

The highest shares are in the South and Appalachia. In 2023 it was 27% of adults in Greene County, Alabama, and 5% in Madison County, Idaho, home to a college town with a very young population. Allowing for age, Madison County is about average, at 11%.

## Data

- `data/diabetes-by-county-2023.csv`: one row per county for 2023, with the share of adults, the CDC's 95% range, the age-adjusted share and the number of adults.
- `data.csv`: one row per county and year, 2004 to 2013, for 3,057 counties and 56 of Puerto Rico's 78 municipios. About 90 counties are missing, among them Dallas County, Texas.

## Before you use it

- **Diagnosed diabetes only.** People who have it and have not been told are not counted.
- **Modelled estimates.** The CDC works out county figures from a national telephone survey and census data. The ranges are wide for small counties, and the CDC warns against using them to judge local programmes.
- **The two files come from different CDC projects and models.** The older file counts adults aged 20 and over and pools three years of surveys; the 2023 file counts adults aged 18 and over. The national rise is clear, though part of it is an older population. Do not read a small change in one county as real.
- **Use the age-adjusted share to compare places.** Counties with older people have more diabetes.
- **No 2023 figures for Kentucky and Pennsylvania,** whose 2023 survey data the CDC could not use, nor for Loving County, Texas, which has 43 residents. Puerto Rico is only in the older file. The 31 million is the CDC's national share, 12.0%, times all 262 million US adults, so it assumes those two states are like the rest.
- **Joining the two files.** County codes in the older file have lost their leading zero (1001, not 01001). Connecticut has eight counties in the older file and nine planning regions in 2023, which do not match, and a few Alaska areas have changed too.
- **One county name is damaged in the CDC's file.** In the 2023 file Doña Ana County, New Mexico (35013) appears as "DoÃ±a Ana", as the CDC's table gives it; it is kept as published. The older file spells it correctly.

## Source and licence

The 2023 estimates are from the CDC's [PLACES county data](https://data.cdc.gov/500-Cities-Places/PLACES-Local-Data-for-Better-Health-County-Data-20/swc5-untb), 2025 release, in the public domain, read on 26 December 2026. `python3 scripts/fetch_2023.py` rebuilds the file.

The 2004 to 2013 estimates are from the [Centers for Disease Control and Prevention](https://www.cdc.gov/diabetes/php/data-research/index.html) (CDC), whose work is in the US public domain. John Snow Labs prepared this file in 2016 and labelled its version "John Snow Labs Standard License". Figures for 2013 match the CDC percentages published in the 2017 County Health Rankings for all 3,051 counties compared. The CDC has since moved its county tables, and this older series stops at 2013.
