"""Pull the newest Census numbers for four Iowa counties and rebuild the tables.

Writes `data/processed/county_comparison/` and the Scott County tables in
`data/processed/timeseries_analysis/`. The "Census refresh" workflow runs this
once a month and opens a pull request when something changed.

    python scripts/refresh_census.py              # all years, up to the newest
    python scripts/refresh_census.py --last 2021  # stop at a year
    python scripts/refresh_census.py --check      # only check the codes, no key needed

It needs a free key from https://api.census.gov/data/key_signup.html in the
environment variable CENSUS_API_KEY.

The source is the American Community Survey (ACS), 5-year estimates. A figure
"for 2021" is an average over 2017 to 2021.
"""

import argparse
import os
import sys
import time
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import requests

OUT = Path(__file__).resolve().parent.parent / "data" / "processed"
API = "https://api.census.gov/data/{year}/acs/acs5"
FIRST_YEAR = 2009

COUNTIES = {
    "163": ("Scott County", "Scott County (Davenport/Bettendorf)"),
    "113": ("Linn County", "Linn County (Cedar Rapids)"),
    "013": ("Black Hawk County", "Black Hawk County (Waterloo)"),
    "061": ("Dubuque County", "Dubuque County (Dubuque)"),
}
SCOTT = COUNTIES["163"][1]

# Our name -> (Census code, words its official label must contain).
# The labels are checked on every run: a code that is one step off counts the
# wrong people without any error, which is what happened here in 2025.
VARIABLES = {
    "total_population": ("B01003_001E", "total"),
    "median_age": ("B01002_001E", "median age"),
    "median_household_income": ("B19013_001E", "median household income"),
    "per_capita_income": ("B19301_001E", "per capita income"),
    "median_home_value": ("B25077_001E", "median value"),
    "median_gross_rent": ("B25064_001E", "median gross rent"),
    "poverty_total": ("B17001_001E", "total"),
    "poverty_below": ("B17001_002E", "below poverty level"),
    "labor_force": ("B23025_003E", "civilian labor force"),
    "unemployed": ("B23025_005E", "unemployed"),
    "adults_25_plus": ("B15003_001E", "total"),
    "bachelors": ("B15003_022E", "bachelor's degree"),
    "masters": ("B15003_023E", "master's degree"),
    "professional": ("B15003_024E", "professional school degree"),
    "doctorate": ("B15003_025E", "doctorate degree"),
}
# These two tables start later than the others, so earlier years stay empty.
TABLE_STARTS = {"B23025": 2011, "B15003": 2012}

EDUCATION = "bachelor's_degree_or_higher_pct"
METRICS = [
    "median_household_income",
    "per_capita_income",
    "poverty_rate_pct",
    "unemployment_rate_pct",
    EDUCATION,
    "median_home_value",
    "median_gross_rent",
    "total_population",
    "median_age",
]
COMPARED = [METRICS[i] for i in (7, 0, 1, 2, 3, 4, 5, 6, 8)]
GROWTH = [
    "median_household_income",
    "per_capita_income",
    "median_home_value",
    "total_population",
    "median_gross_rent",
]


class CensusError(Exception):
    """The Census service did not give an answer we can trust."""


def get_json(url, params=None, missing_ok=False):
    """Read one address, trying again when the network or service stumbles."""
    for attempt in range(4):
        if attempt:
            time.sleep(2**attempt)
        try:
            reply = requests.get(url, params=params, timeout=30)
        except requests.RequestException as error:
            # Only the kind of error: the full text holds the address and the key.
            problem = type(error).__name__
            continue
        if reply.status_code == 404 and missing_ok:
            return None
        if reply.status_code >= 500 or reply.status_code == 429:
            problem = f"HTTP {reply.status_code}"
            continue
        if reply.status_code != 200:
            raise CensusError(f"{url}: HTTP {reply.status_code}: {reply.text[:200]}")
        try:
            return reply.json()
        except ValueError:
            # Asked without a valid key, the service can answer with a web page.
            raise CensusError(
                f"{url}: a web page came back instead of data. "
                "The key in CENSUS_API_KEY is probably missing or not active yet."
            ) from None
    raise CensusError(f"{url}: no answer after 4 tries ({problem})")


def codes_for(year):
    """The variables whose table exists in that year."""
    return {
        name: code
        for name, (code, _) in VARIABLES.items()
        if year >= TABLE_STARTS.get(code.split("_")[0], FIRST_YEAR)
    }


def newest_year(today=None):
    """The newest year the Census has published."""
    this_year = (today or date.today()).year
    for year in range(this_year - 1, FIRST_YEAR, -1):
        if get_json(f"{API.format(year=year)}/variables/B01003_001E.json", missing_ok=True):
            return year
    raise CensusError("found no published year")


def check_labels(year):
    """Stop if a code does not mean what we think it means."""
    for name, code in codes_for(year).items():
        about = get_json(f"{API.format(year=year)}/variables/{code}.json")
        text = about.get("label", "").lower().replace("\u2019", "'")
        if VARIABLES[name][1] not in text:
            raise CensusError(f"{code} is '{about.get('label')}', not {name}")


def fetch_year(year, key):
    """One row per county for one year."""
    codes = codes_for(year)
    params = {
        "get": ",".join(codes.values()),
        "for": "county:" + ",".join(COUNTIES),
        "in": "state:19",
        "key": key,
    }
    header, *rows = get_json(API.format(year=year), params)
    found = {row[header.index("county")]: dict(zip(header, row)) for row in rows}
    if set(found) != set(COUNTIES):
        raise CensusError(f"{year}: got counties {sorted(found)}")
    records = []
    for fips in COUNTIES:
        record = {"year": year, "county_fips": fips}
        for name, code in codes.items():
            value = found[fips][code]
            # The Census writes "no figure" as a large negative number.
            number = np.nan if value is None else float(value)
            record[name] = np.nan if number < 0 else number
        records.append(record)
    return records


def timeseries(records):
    """Every county and year, with the percentages worked out."""
    raw = pd.DataFrame(records)
    for name in VARIABLES:
        if name not in raw:
            raw[name] = np.nan
    higher = raw[["bachelors", "masters", "professional", "doctorate"]].sum(
        axis=1, min_count=4
    )
    table = pd.DataFrame(
        {
            "year": raw["year"],
            "state_fips": 19,
            "county_fips": raw["county_fips"],
            "county_name": raw["county_fips"].map(lambda f: COUNTIES[f][0]),
            "median_household_income": raw["median_household_income"],
            "per_capita_income": raw["per_capita_income"],
            "poverty_rate_pct": raw["poverty_below"] / raw["poverty_total"] * 100,
            "unemployment_rate_pct": raw["unemployed"] / raw["labor_force"] * 100,
            "bachelor's_degree": raw["bachelors"],
            "bachelor's_degree_or_higher": higher,
            EDUCATION: higher / raw["adults_25_plus"] * 100,
            "median_home_value": raw["median_home_value"],
            "median_gross_rent": raw["median_gross_rent"],
            "total_population": raw["total_population"],
            "median_age": raw["median_age"],
            "county": raw["county_fips"].map(lambda f: COUNTIES[f][1]),
        }
    )
    percents = [c for c in table if c.endswith("_pct")]
    table[percents] = table[percents].round(2)
    order = {fips: i for i, fips in enumerate(COUNTIES)}
    return table.sort_values(
        ["county_fips", "year"],
        key=lambda c: c.map(order) if c.name == "county_fips" else c,
    ).reset_index(drop=True)


def compare(table):
    """The newest year side by side, and each county's place (1 is best)."""
    newest = table[table["year"] == table["year"].max()]
    side = newest.set_index("county")[["year"] + COMPARED]
    places = side.copy()
    for name in COMPARED:
        low_is_best = name in ("poverty_rate_pct", "unemployment_rate_pct")
        # A place among some of the counties would mislead, so all or none.
        complete = side[name].notna().all()
        places[name] = side[name].rank(ascending=low_is_best) if complete else np.nan
    return side, places


def growth(table):
    """How far each county moved from the first year to the newest."""
    rows = {}
    for county, one in table.groupby("county", sort=False):
        first, last = one.iloc[0], one.iloc[-1]
        row = {}
        for name in GROWTH:
            total = (last[name] - first[name]) / first[name] * 100
            row[f"{name}_total_growth_pct"] = total
            row[f"{name}_annual_growth_pct"] = total / (last["year"] - first["year"])
        rows[county] = row
    return pd.DataFrame(rows).T.rename_axis("county")


def trend(one, name):
    """A straight line through one county's figures.

    There is no "significant" column: each figure averages five years, so
    neighboring years share most of their data and the usual test doesn't hold.
    """
    data = one[["year", name]].dropna()
    if len(data) < 3:
        return None
    slope, intercept = np.polyfit(data["year"], data[name], 1)
    misses = data[name] - (intercept + slope * data["year"])
    spread = data[name] - data[name].mean()
    start, end = data[name].iloc[0], data[name].iloc[-1]
    total = (end - start) / start * 100
    return {
        "metric": name,
        "n_observations": len(data),
        "slope": slope,
        "intercept": intercept,
        "r_squared": 1 - (misses**2).sum() / (spread**2).sum(),
        "rmse": np.sqrt((misses**2).mean()),
        "mae": misses.abs().mean(),
        "start_value": start,
        "end_value": end,
        "total_growth_pct": total,
        "avg_annual_growth_pct": total / (data["year"].iloc[-1] - data["year"].iloc[0]),
        "trend_direction": "Increasing" if slope > 0 else "Decreasing",
    }


def build(table):
    """Every output file, by its path under data/processed."""
    side, places = compare(table)
    scott = table[table["county"] == SCOTT].set_index("year")[METRICS]
    trends = [trend(scott.reset_index(), name) for name in METRICS]
    changes = scott.pct_change(fill_method=None) * 100
    return {
        "county_comparison/all_counties_timeseries.csv": table.set_index("year"),
        "county_comparison/county_comparison_latest.csv": side,
        "county_comparison/county_rankings_latest.csv": places,
        "county_comparison/county_growth_rates.csv": growth(table),
        "timeseries_analysis/correlation_matrix.csv": scott.corr(),
        "timeseries_analysis/trend_analysis_results.csv": pd.DataFrame(
            [t for t in trends if t]
        ).set_index("metric"),
        "timeseries_analysis/yoy_growth_rates.csv": changes.add_suffix("_pct_change"),
    }


def write(files, out=OUT):
    for name, frame in files.items():
        path = out / name
        path.parent.mkdir(parents=True, exist_ok=True)
        # Ten digits are plenty, and keep tiny rounding noise out of the changes.
        frame.to_csv(path, float_format="%.10g")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--last", type=int, help="newest year to fetch")
    parser.add_argument(
        "--check", action="store_true", help="check the codes and fetch no figures"
    )
    args = parser.parse_args()
    key = os.getenv("CENSUS_API_KEY")
    if not key and not args.check:
        raise CensusError("CENSUS_API_KEY is not set. The Census needs a free key.")
    last = args.last or newest_year()
    check_labels(last)
    if args.check:
        print(f"All {len(VARIABLES)} codes mean what we expect in {last}, the newest year.")
        print("No figures were fetched.")
        return
    records = []
    for year in range(FIRST_YEAR, last + 1):
        records += fetch_year(year, key)
        print(f"{year}: {len(COUNTIES)} counties")
    write(build(timeseries(records)))
    print(f"Done. The newest year is {last}.")


if __name__ == "__main__":
    try:
        main()
    except CensusError as error:
        sys.exit(f"Stopped, and nothing was written: {error}")
