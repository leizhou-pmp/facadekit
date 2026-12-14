# Calculation report export

`CalculationReport` stores project metadata, calculation type, inputs,
results, assumptions, warnings and a UTC timestamp. PDF generation is optional:

```bash
python -m pip install -e '.[pdf]'
```

```python
from pathlib import Path
from facadekit.report import CalculationReport, render_pdf_report

report = CalculationReport(
    title="Facade mullion calculation",
    project_name="Example project",
    calculation_type="Simply supported beam",
    inputs={"Span": "3.6 m", "Net pressure": "-1.0 kPa"},
    results={"Maximum moment": "2.4 kN·m", "Deflection": "7.2 mm"},
    assumptions=("Prismatic elastic member.",),
    warnings=("Engineering review required; not a compliance certificate.",),
)
Path("calculation-report.pdf").write_bytes(render_pdf_report(report))
```

The report renderer presents supplied data; it does not regenerate the model,
independently verify calculations, or certify design compliance.
