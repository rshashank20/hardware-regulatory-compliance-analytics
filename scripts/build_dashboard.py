from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
template=(ROOT/'scripts/dashboard_template.html').read_text()
data=(ROOT/'data/dashboard_data.json').read_text().replace('</','<\\/')
(ROOT/'assets/Hardware_Compliance_Dashboard.html').write_text(template.replace('__DATA__',data))
