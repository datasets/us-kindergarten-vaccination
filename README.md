The share of US kindergartners with a vaccine exemption rose from 2.5% in 2019-20 to 4.2% in 2025-26, a record, while MMR coverage fell from 95.2% to 92.4%, below the 95% usually needed to stop measles spreading. In Idaho 17.5% of kindergartners had an exemption. This dataset gives vaccination coverage (MMR, DTaP, polio, hepatitis B and chickenpox) and exemptions among kindergartners for every state and the nation, each school year since 2009-10, from the CDC.

Updated annually when the CDC adds a school year (see Upkeep).

## What stands out

- **Exemptions at a record.** 4.2% of kindergartners had an exemption from one or more required vaccines in 2025-26, almost all non-medical (4.0%), against 2.5% in 2019-20.
- **Fewer states reach 95% for MMR.** Of the 48 states reporting MMR coverage each year, 20 reached 95% in 2019-20 and 10 in 2025-26.
- **Exemptions vary hugely by state.** In 2025-26 they topped 10% in Idaho (17.5%), Utah (12.7%), Oregon (11.0%) and Arizona (10.6%), and were 0.1% or less in California, New York and West Virginia, where CDC records no non-medical exemptions.

## Data

### data/national.csv

United States estimates by school year, 2009-10 to 2025-26 (17 rows; CDC gives no national figures for 2010-11): `mmr_pct`, `dtap_pct`, `polio_pct`, `any_exemption_pct`, `non_medical_exemption_pct` and `medical_exemption_pct`.

### data/kindergarten-vaccination.csv

CDC's full table (8,753 rows): one row per school year, place, vaccine and dose. `geography` is a state, DC, a separately reported city or part of a state (New York City, the rest of New York, Houston), United States or U.S. Median (the median of the states). `coverage_pct` is the percent vaccinated, or with the exemption; where it is empty, `status` says why (not available, not required by the state, or not reported). Also `population` (the kindergarten population), `percent_surveyed`, `exemptions` (number, where given), `survey_type` and CDC's `footnotes` symbols. `vaccine` "MMR (PAC)" is potentially achievable coverage: coverage plus kindergartners without an exemption who are not yet up to date.

Compared with CDC's table: column names are plain, coverage codes move to `status`, an empty dose becomes "required doses" ("potentially achievable" for MMR (PAC)), and whitespace is tidied.

## Caveats

- **States measure differently.** Some survey every school (census), others sample or rely on voluntary responses, and requirements and exemption rules differ by state and year; `survey_type` and `footnotes` record this. Some of CDC's footnote symbols arrive garbled (about 200 rows show a replacement character); they are kept as published. Compare a state with itself over time more safely than with other states.
- **Exemptions are not the only gap.** Some kindergartners are neither vaccinated nor exempt (for example, still catching up or out of compliance), so coverage plus exemptions does not add to 100%.

## Source and licence

Source: Centers for Disease Control and Prevention, National Center for Immunization and Respiratory Diseases, "Vaccination Coverage and Exemptions among Kindergartners" (SchoolVaxView), https://data.cdc.gov/Vaccinations/Vaccination-Coverage-and-Exemptions-among-Kinderga/ijqb-a7ye, last updated 28 August 2026, retrieved 19 December 2026. `archive/` holds the table and its metadata as downloaded and `sources.json` (URLs, sizes, sha256).

Licence: public domain. The data are a work of the US federal government and are not subject to copyright in the United States. Please credit the CDC.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads the table on the 10th of every month and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if CDC's columns change. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
