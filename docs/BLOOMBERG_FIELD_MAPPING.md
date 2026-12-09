# Bloomberg Field Mapping

## Access mode
APPROVED_SAMPLE

Source: data/sample/bloomberg_reference_sample.json
Reference: MarketPulse TD08–TD12 Handbook, TD09.
Live connectivity: not demonstrated.

## Market instruments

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