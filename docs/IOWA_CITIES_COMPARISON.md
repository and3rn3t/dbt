# Iowa Major Cities Comparative Analysis Report

> **Correction, January 2027: the education figures for Scott County here were wrong, and are now corrected in place.**
> The scripts asked the Census for the wrong codes, so associate's degrees were counted as
> bachelor's degrees. That made Scott County look far better educated than it is, and put it first.
> The other counties used the right codes. Conclusions that rest on that lead don't hold either.
> The right figure for 2021 is 33.6%: second of the four, behind Linn (34.3%) and ahead of
> Dubuque (32.1%) and Black Hawk (29.5%). By 2024 Scott County is first, with 36.6%.
> The rest of this page is as it was written in October 2025. For the current figures, see
> [`data/processed/county_comparison`](../data/processed/county_comparison).

**Analysis Date:** October 7, 2025  
**Data Source:** U.S. Census Bureau ACS 5-Year Estimates (2009-2021)  
**Analysis Period:** 13 years of comprehensive data

---

## Executive Summary

This report presents a comprehensive comparative analysis of four major Iowa counties, covering economic, demographic, educational, and housing metrics over 13 years (2009-2021). Using real Census data, we analyzed **52 data points** across **4 counties** to identify strengths, growth patterns, and competitive positioning.

### Counties Analyzed

1. **Scott County** (Davenport & Bettendorf) - Population: 174,170
2. **Linn County** (Cedar Rapids) - Population: 226,706
3. **Black Hawk County** (Waterloo) - Population: 131,144
4. **Dubuque County** (Dubuque) - Population: 99,266

---

## Overall Rankings

### 🏆 Top Performers (Average Rank Across All Metrics)

**Tied for 1st Place:**

- **Scott County (Davenport/Bettendorf):** 2.00 average rank
- **Linn County (Cedar Rapids):** 2.00 average rank

**3rd Place:**

- **Dubuque County (Dubuque):** 2.33 average rank

**4th Place:**

- **Black Hawk County (Waterloo):** 3.67 average rank

---

## Category Analysis

### 💼 Economic Prosperity

**Winner: Linn County (Cedar Rapids)**

**Rankings:**

1. Linn County - Highest income levels
2. Scott County (tie) / Dubuque County (tie)
4. Black Hawk County

**Key Findings:**

- **Linn County leads** with median household income of **$70,398** (2021)
- **Dubuque County** shows highest growth: **3.50% annually** (2009-2021)
- All counties showed **33-42% total income growth** over the period
- Income growth rates remarkably consistent (2.76%-3.50% annually)

### 📚 Education

**Winner: Linn County (Cedar Rapids)** (corrected in January 2027, was Scott County)

**Rankings, bachelor's degree or higher (2021), from `all_counties_timeseries.csv`:**

1. Linn County - 34.3%
2. Scott County - ~~43.5%~~ 33.6%
3. Dubuque County - 32.1%
4. Black Hawk County - 29.5%

**Key Findings:**

- ~~Scott County maintains consistent lead in education attainment~~ Scott and Linn County are close in every year
- Gap between #1 and #4 is **4.8 percentage points** (was 13.8)
- All counties show upward trends in education levels
- Education strongly correlates with income across all counties (r=0.41-0.50)

### 🏠 Housing Market

**Winner: Scott County (Davenport/Bettendorf)**

**Rankings (Median Home Value 2021):**

1. Dubuque County - **$186,600**
2. Scott County - $172,100
3. Linn County - $167,900
4. Black Hawk County - $154,700

**Rankings (Rent Affordability):**

1. Scott County - **$851** median rent
2. Black Hawk County - $795
3. Dubuque County - $785
4. Linn County - $748

**Key Findings:**

- **Dubuque County** leads in home value growth: **3.32% annually**
- **Scott County** shows strongest rent growth: **3.01% annually**
- All counties experienced **26-40% increase** in home values (2009-2021)
- Rent increased **35-50%** across all counties

### 💪 Economic Health (Poverty & Unemployment)

**Winner: Linn County (Cedar Rapids)**

**2021 Poverty Rates:**

1. Dubuque County - **9.5%** (lowest)
2. Linn County - 9.6%
3. Scott County - 11.9%
4. Black Hawk County - 14.9%

**2021 Unemployment Rates:**

1. Linn County - **3.9%** (lowest)
2. Dubuque County - 4.0%
3. Scott County - 4.2%
4. Black Hawk County - 5.2%

**Key Findings:**

- All counties show **strong negative correlation** between unemployment and income (r=-0.75 to -0.83)
- Unemployment rates declined from 2009-2021 across all counties
- Poverty rates remain persistent despite income growth
- Economic health gap between best and worst performer is significant

### 👥 Demographics

**Winner: Scott County (Davenport/Bettendorf)**

**Population (2021):**

1. Linn County - **226,706** (largest)
2. Scott County - 174,170
3. Black Hawk County - 131,144
4. Dubuque County - 99,266

**Median Age (2021):**

1. Scott County - **38.8 years** (youngest)
2. Dubuque County - 38.7 years
3. Linn County - 37.9 years
4. Black Hawk County - 35.7 years

**Population Growth (2009-2021):**

1. Linn County - **0.96% annually** (+11.52% total)
2. Dubuque County - 0.60% annually
3. Scott County - 0.57% annually
4. Black Hawk County - 0.26% annually (+3.16% total)

---

## Growth Rate Analysis (2009-2021)

### Annual Growth Rates Comparison

| Metric | Scott County | Linn County | Black Hawk | Dubuque |
|--------|--------------|-------------|------------|---------|
| **Median Household Income** | 2.80% | 2.80% | 2.76% | **3.50%** ⭐ |
| **Per Capita Income** | 3.42% | 2.99% | **3.80%** ⭐ | 3.87% ⭐ |
| **Median Home Value** | 2.76% | 2.16% | 2.99% | **3.32%** ⭐ |
| **Population** | 0.57% | **0.96%** ⭐ | 0.26% | 0.60% |
| **Median Rent** | 3.01% | 2.91% | 3.25% | **4.15%** ⭐ |

**Key Insights:**

- **Dubuque County** shows strongest overall growth momentum
- **Linn County** dominates population growth (nearly 1% annually)
- All counties show consistent income growth (2.76-3.50%)
- Rent growth outpaces home value growth in all counties

---

## Scott County (Davenport/Bettendorf) Deep Dive

### Overall Performance

- **Overall Rank:** Tied #1 (with Linn County)
- **Average Rank Score:** 2.00
- **Category Wins:** ~~Education (1st)~~ (2nd in 2021), Housing Market (1st), Demographics (1st)

### Top 3 Strengths

1. **Education Leadership** 🎓
   - ~~Rank #1~~ Rank #2: Bachelor's degree or higher at ~~43.5%~~ 33.6%
   - ~~Nearly 10 percentage points above nearest competitor~~ 0.7 points behind Linn County
   - Consistently high education levels across all 13 years

2. **Housing Affordability** 🏠
   - Rank #1: Median gross rent of $851
   - Balanced home values at $172,100
   - Strong rent growth (3.01% annually) indicates demand

3. **Median Age Demographics** 👥
   - Rank #1: Median age of 38.8 years
   - Youngest among comparison counties
   - Indicates dynamic, working-age population

### Top 3 Areas for Improvement

1. **Median Household Income** 💰
   - Rank #3: $67,675 (below Linn and Dubuque)
   - Gap to leader (Linn): $2,723
   - Despite high education, income lags peers

2. **Poverty Rate** 📊
   - Rank #3: 11.9%
   - Above both Linn (9.6%) and Dubuque (9.5%)
   - Opportunity to leverage education advantage

3. **Unemployment Rate** 🔧
   - Rank #3: 4.2%
   - Slightly above Linn (3.9%) and Dubuque (4.0%)
   - Economic health indicators could improve

### Competitive Position

**Scott County excels in:**

- Education attainment (~~clear leader~~ close second)
- Housing market positioning
- Demographic vitality (younger population)
- Balanced growth across multiple sectors

**Opportunities:**

- Translate education advantage into higher incomes
- Address poverty rate relative to education levels
- Close unemployment gap with top performers

---

## Cross-County Correlation Patterns

### Strong Positive Correlations (All Counties)

1. **Income ↔ Home Value** (r = 0.92-0.90)
   - Income growth strongly predicts housing appreciation
   - Universal pattern across all four counties

2. **Per Capita ↔ Median Household Income** (r = 0.97)
   - Household and individual income move in lockstep
   - Indicates consistent income distribution patterns

3. **Education ↔ Income** (r = 0.41-0.50)
   - Higher education levels associated with higher income
   - Relationship holds across all counties

### Strong Negative Correlations (All Counties)

1. **Unemployment ↔ Income** (r = -0.75 to -0.83)
   - Lower unemployment strongly predicts higher income
   - Most consistent inverse relationship observed

2. **Poverty ↔ Income** (r = -0.47 to -0.59)
   - Higher income reduces poverty rates
   - Weaker than unemployment correlation

3. **Education ↔ Unemployment** (r = -0.31)
   - Higher education modestly reduces unemployment
   - Relationship weaker than expected

---

## Time Series Trends (2009-2021)

### Major Patterns Observed

1. **Consistent Income Growth**
   - All counties: 33-42% total growth over 13 years
   - No major disruptions or reversals
   - Upward trajectory maintained despite economic cycles

2. **Housing Appreciation**
   - Home values increased 26-40% across all counties
   - Dubuque showed strongest appreciation (39.8% total)
   - Acceleration visible post-2016

3. **Unemployment Decline**
   - All counties reduced unemployment from 2009 peaks
   - Black Hawk showed most improvement (from 8.2% to 5.2%)
   - 2020 COVID spike visible, but rapid recovery

4. **Education Advancement**
   - Bachelor's degree attainment increased in all counties
   - Scott County maintained consistent lead
   - Gap between counties remained stable

5. **Rent Surge**
   - Fastest growing metric across all counties (35-50% growth)
   - Dubuque leads at 49.8% total growth
   - Affordability pressures evident

---

## Economic Insights & Recommendations

### Regional Economic Patterns

1. **Education Drives Prosperity**
   - Counties with higher education show better economic outcomes
   - Scott County's education leadership pays dividends
   - Investment in education remains critical

2. **Population Growth Varies Significantly**
   - Linn County's 0.96% annual growth indicates strong attraction
   - Black Hawk's 0.26% growth suggests challenges
   - Population growth correlates with economic vitality

3. **Housing Affordability Under Pressure**
   - Rent growth (3-4% annually) outpaces income growth
   - All counties facing affordability challenges
   - Policy interventions may be needed

4. **Economic Health Gap Persistent**
   - Black Hawk County consistently ranks last
   - Gap in poverty and unemployment significant
   - Targeted economic development needed

### Scott County Strategic Recommendations

1. **Leverage Education Advantage**
   - ~~Highest~~ Second-highest education attainment, third-highest income
   - Opportunity: Attract higher-paying employers
   - Focus on knowledge economy sectors

2. **Address Poverty-Education Paradox**
   - 11.9% poverty despite ~~43.5%~~ 33.6% bachelor's degrees
   - Suggests income inequality within county
   - Need targeted support for lower-income residents

3. **Maintain Competitive Position**
   - Currently tied for #1 overall
   - Continue investments in education and quality of life
   - Monitor Dubuque's strong growth momentum

4. **Housing Market Strategy**
   - Rent growth (3.01%) sustainable but accelerating
   - Opportunity to position as affordable alternative to Linn
   - Balance growth with affordability

---

## Comparative Advantages by County

### Linn County (Cedar Rapids)

**Strengths:**

- Highest income levels ($70,398 median)
- Largest population (226,706)
- Strongest population growth (0.96% annually)
- Best economic health (lowest unemployment)

**Challenges:**

- Lower education attainment (34.8%)
- Highest rent ($851... tied with Scott)
- Home appreciation lagging (2.16% annually)

### Black Hawk County (Waterloo)

**Strengths:**

- Strong per capita income growth (3.80% annually)
- Improving unemployment (down from 8.2% to 5.2%)
- Moderate rent levels ($795)

**Challenges:**

- Lowest in most economic metrics
- Weakest population growth (0.26% annually)
- Highest poverty rate (14.9%)
- Lowest education attainment (29.7%)

### Dubuque County (Dubuque)

**Strengths:**

- Lowest poverty rate (9.5%)
- Highest home value growth (3.32% annually)
- Strongest overall growth momentum
- Highest income growth (3.50% annually)

**Challenges:**

- Smallest population (99,266)
- Lower education attainment (32.2%)
- Rapid rent growth (4.15% annually) may impact affordability

---

## Data Quality & Methodology

### Data Sources

- **Primary:** U.S. Census Bureau ACS 5-Year Estimates
- **Years:** 2009-2021 (13 years)
- **Geography:** County-level data
- **Reliability:** High (official government statistics)

### Metrics Analyzed

- **Demographics:** Population, median age
- **Income:** Median household income, per capita income, poverty rate
- **Education:** Bachelor's degree or higher percentage
- **Employment:** Unemployment rate
- **Housing:** Median home value, median gross rent

### Limitations

- Education data unavailable for 2009-2011 (Census API limitation)
- Employment data unavailable for 2009-2010
- ACS 5-year estimates represent rolling averages
- County-level data may mask city-specific variations

### Analysis Approach

1. Loaded real Census data for all four counties
2. Created unified time series dataset (13 years × 4 counties = 52 observations)
3. Calculated annual and total growth rates
4. Performed correlation analysis
5. Generated rankings across 9 key metrics
6. Created visualizations for multi-dimensional comparison

---

## Key Takeaways

### ✅ Regional Strengths

1. **Consistent Growth:** All counties show positive income growth over 13 years
2. **Unemployment Improvement:** Every county reduced joblessness significantly
3. **Education Progress:** Bachelor's degree attainment increasing region-wide
4. **Economic Resilience:** Recovery from 2009 recession and 2020 pandemic evident

### ⚠️ Common Challenges

1. **Housing Affordability:** Rent growth outpacing income in all counties
2. **Poverty Persistence:** Despite growth, poverty rates remain high
3. **Income Inequality:** Education gains not always translating to income gains
4. **Variable Growth:** Population growth varies significantly by county

### 💡 Strategic Insights

1. **Scott County's Position:** Tied for #1 overall, ~~with clear education leadership~~ (worked out with the wrong education rank)
2. **Linn County's Scale:** Largest population and strongest economic metrics
3. **Dubuque's Momentum:** Highest growth rates signal emerging competitive threat
4. **Black Hawk's Challenge:** Significant gaps in most metrics require focused intervention

---

## Files Generated

This analysis produced the following outputs:

### Data Files (c:\git\dbt\data\processed\county_comparison\)

1. **county_comparison_latest.csv** - Latest year snapshot comparison
2. **county_rankings_latest.csv** - Rankings across all metrics
3. **county_growth_rates.csv** - Annual and total growth calculations
4. **all_counties_timeseries.csv** - Full 13-year dataset for all counties

### Analysis Notebook

- **iowa_cities_comparison.ipynb** - Complete analysis with 17 sections

### Raw Data (c:\git\dbt\data\raw\)

- **linn_county_unified_timeseries.csv**
- **black_hawk_county_unified_timeseries.csv**
- **dubuque_county_unified_timeseries.csv**
- Plus 15 individual category files per county

---

## Next Steps & Future Analysis

### Recommended Follow-Up Analyses

1. **City-Level Deep Dive**
   - Analyze Davenport vs Bettendorf within Scott County
   - Compare Cedar Rapids metro vs outlying areas
   - Understand intra-county variation

2. **Sector-Specific Analysis**
   - Employment by industry sector
   - Wage levels by occupation
   - Economic diversity index

3. **Housing Affordability Study**
   - Price-to-income ratios
   - Rent burden analysis
   - Affordability index over time

4. **Demographic Segmentation**
   - Age cohort analysis
   - Race and ethnicity patterns
   - Migration patterns (in/out flows)

5. **Economic Impact Modeling**
   - What-if scenarios for policy changes
   - ROI on education investments
   - Economic development projections

6. **Expand Geographic Scope**
   - Add more Iowa counties
   - Include neighboring states for regional context
   - National benchmarking

---

## Technical Notes

### Reproducibility

All analysis is fully reproducible:

```bash
# 1. Fetch comparison data
python scripts/fetch_comparison_counties.py

# 2. Run analysis notebook
jupyter lab notebooks/iowa_cities_comparison.ipynb
```

### Dependencies

- Python 3.11+
- pandas, numpy, matplotlib, seaborn, scipy
- Jupyter notebook environment
- Census API access (optional, improves rate limits)

### Performance

- Data fetch: ~3-4 minutes for 3 counties
- Analysis execution: <30 seconds
- Total time: ~5 minutes start to finish

---

## Conclusion

This comprehensive analysis of Iowa's four major counties reveals a competitive and dynamic economic landscape. **Scott County (Davenport/Bettendorf)** and **Linn County (Cedar Rapids)** emerge as co-leaders, each with distinct advantages:

- **Scott County** excels in education, housing affordability, and demographic vitality
- **Linn County** leads in income, population scale, and economic health

**Dubuque County** shows the strongest growth momentum and lowest poverty, positioning itself as an emerging competitor. **Black Hawk County** faces significant challenges but shows improvement trends.

For **Scott County specifically**, the analysis highlights a strong competitive position built on educational excellence, but reveals opportunities to translate that advantage into higher incomes and reduced poverty. The county's tied #1 ranking reflects a well-balanced economy with room for strategic improvement.

**The data supports a positive outlook** for all four counties, with consistent growth trends and economic resilience demonstrated across the 13-year period. Regional cooperation and targeted strategic investments can help maintain this momentum while addressing shared challenges around housing affordability and economic inclusion.

---

**Report Prepared:** October 7, 2025  
**Data Through:** 2021 (most recent ACS 5-year estimates)  
**Next Update:** 2026 (when 2022 data becomes available)

---

*For questions or additional analysis requests, contact the data analytics team.*
