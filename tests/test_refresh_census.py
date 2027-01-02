"""Tests for the monthly Census refresh. None of them uses the network."""

import re
from pathlib import Path

import pandas as pd
import pytest

from scripts import refresh_census as census

SCRIPTS = Path(census.__file__).parent
# The Census Bureau's own list for table B15003, from the associate's degree up.
OFFICIAL = {
    "B15003_021E": "associate",
    "B15003_022E": "bachelor",
    "B15003_023E": "master",
    "B15003_024E": "professional",
    "B15003_025E": "doctorate",
}


class Reply:
    def __init__(self, body=None, status=200):
        self.body, self.status_code, self.text = body, status, str(body)

    def json(self):
        if self.body is None:
            raise ValueError("not JSON")
        return self.body


def records(years=(2011, 2012, 2013), bachelors=20):
    """Made-up counties where the right percentages are easy to see."""
    rows = []
    for place, fips in enumerate(census.COUNTIES):
        for step, year in enumerate(years):
            row = {name: 100.0 + place + step for name in census.codes_for(year)}
            if "bachelors" in row:
                row.update(adults_25_plus=200, bachelors=bachelors, masters=6)
                row.update(professional=3, doctorate=1)
            rows.append({"year": year, "county_fips": fips, **row})
    return rows


@pytest.mark.parametrize("script", sorted(p.name for p in SCRIPTS.glob("fetch_*.py")))
def test_every_script_uses_the_right_degree_codes(script):
    text = (SCRIPTS / script).read_text(encoding="utf-8")
    for code, label in re.findall(r'"(B15003_02[1-5]E)"(?:: "|,  # )([^"\n]+)', text):
        assert OFFICIAL[code] in label.lower(), f"{code} is not {label}"


def test_our_own_codes_match_the_official_list():
    for name, word in [("bachelors", "bachelor"), ("doctorate", "doctorate")]:
        assert OFFICIAL[census.VARIABLES[name][0]] == word


def test_degrees_are_added_up_and_divided_by_adults():
    table = census.timeseries(records())
    assert table.loc[table.year == 2012, census.EDUCATION].tolist() == [15.0] * 4
    assert table.loc[table.year == 2011, census.EDUCATION].isna().all()


def test_a_missing_county_leaves_the_places_empty():
    table = census.timeseries(records())
    gap = (table.county == census.SCOTT) & (table.year == 2013)
    table.loc[gap, census.EDUCATION] = float("nan")
    _, places = census.compare(table)
    assert places[census.EDUCATION].isna().all()
    assert sorted(places["median_household_income"]) == [1, 2, 3, 4]


def test_low_poverty_is_first_place():
    table = census.timeseries(records())
    table["poverty_rate_pct"] = [4.0] * 3 + [3.0] * 3 + [2.0] * 3 + [1.0] * 3
    _, places = census.compare(table)
    assert places["poverty_rate_pct"].tolist() == [4, 3, 2, 1]


def test_a_shifted_code_stops_the_run(monkeypatch):
    def answer(url, params=None, timeout=None):
        code = url.rsplit("/", 1)[1].removesuffix(".json")
        label = next(w for c, w in census.VARIABLES.values() if c == code)
        return Reply(
            {"label": "Associate's degree" if code == "B15003_022E" else label}
        )

    monkeypatch.setattr(census.requests, "get", answer)
    with pytest.raises(census.CensusError, match="B15003_022E"):
        census.check_labels(2021)


def test_fetch_year_reads_rows_by_county_and_drops_no_figure_codes(monkeypatch):
    def answer(url, params=None, timeout=None):
        codes = params["get"].split(",")
        rows = [
            ["-666666666" if code == "B25064_001E" else fips for code in codes]
            + ["19", fips]
            for fips in reversed(census.COUNTIES)
        ]
        return Reply([codes + ["state", "county"], *rows])

    monkeypatch.setattr(census.requests, "get", answer)
    rows = census.fetch_year(2021, "key")
    assert [r["county_fips"] for r in rows] == list(census.COUNTIES)
    assert [r["median_age"] for r in rows] == [163, 113, 13, 61]
    assert all(pd.isna(r["median_gross_rent"]) for r in rows)


def test_the_newest_year_skips_years_not_out_yet(monkeypatch):
    def answer(url, params=None, timeout=None):
        return Reply({"label": "Total"}) if "/2024/" in url else Reply("", 404)

    monkeypatch.setattr(census.requests, "get", answer)
    assert census.newest_year(census.date(2027, 1, 15)) == 2024


def test_a_web_page_instead_of_data_asks_for_a_key(monkeypatch):
    monkeypatch.setattr(census.requests, "get", lambda *a, **k: Reply())
    with pytest.raises(census.CensusError, match="CENSUS_API_KEY"):
        census.fetch_year(2021, "key")


def test_without_a_key_it_stops_before_asking_anything(monkeypatch):
    monkeypatch.delenv("CENSUS_API_KEY", raising=False)
    monkeypatch.setattr(census.sys, "argv", ["refresh_census.py"])
    monkeypatch.setattr(census.requests, "get", lambda *a, **k: pytest.fail("asked"))
    with pytest.raises(census.CensusError, match="free key"):
        census.main()


def test_the_key_never_shows_in_an_error(monkeypatch):
    def fail(url, params=None, timeout=None):
        raise census.requests.ConnectionError(f"{url}?key={params['key']}")

    monkeypatch.setattr(census.requests, "get", fail)
    monkeypatch.setattr(census.time, "sleep", lambda seconds: None)
    with pytest.raises(census.CensusError) as caught:
        census.fetch_year(2021, key="secret-key")
    assert "secret-key" not in str(caught.value)


def test_the_saved_tables_are_what_the_script_would_write(tmp_path):
    table = pd.read_csv(
        census.OUT / "county_comparison/all_counties_timeseries.csv",
        dtype={"county_fips": str},
    )
    files = census.build(table)
    census.write(files, tmp_path)
    for name in files:
        new, saved = tmp_path / name, census.OUT / name
        assert new.read_text() == saved.read_text(), name
