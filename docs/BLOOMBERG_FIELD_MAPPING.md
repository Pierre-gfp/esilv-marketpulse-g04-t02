# Bloomberg Field Mapping

## Access mode
APPROVED_SAMPLE

Source: data/sample/bloomberg_reference_sample.json
Reference: MarketPulse TD08–TD12 Handbook, TD09.
Live connectivity: not demonstrated.


## Market instruments

| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |

`AAPL` and `SP500` are MarketPulse's internal canonical tickers.
In the approved sample, `AAPL US Equity` and `SPX Index` are the provider identifiers.
In TD10, the Bloomberg provider will use each series' `canonical_ticker` as the
`ticker` in every row passed to `analytics.py`.

## Field mapping

The mapping below is based on the instructor-approved sample file `data/sample/bloomberg_reference_sample.json`, using the `AAPL US Equity` instrument series.

The source fields are teaching wrapper keys, not Bloomberg LIVE field mnemonics.

| MarketPulse field | Source field or mapping | Status / notes |
|---|---|---|
| date | `observation_date` | Convert or preserve as a `YYYY-MM-DD` string. |
| ticker | `canonical_ticker` | Preserve `AAPL` for the instrument and `SP500` for the benchmark. |
| open | `open_value` | Convert to `float`. |
| high | `high_value` | Convert to `float`. |
| low | `low_value` | Convert to `float`. |
| close | `close_value` | Convert to `float`. |
| volume | `volume_value` | Convert to `int`. |

All seven canonical fields are available in the approved sample. This mapping will be implemented in TD10 inside `src/providers/bloomberg_provider.py`. It does not demonstrate live Bloomberg connectivity.

## TD10 handoff