# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
n={x['school_year']:x for x in csv.DictReader(open('data/national.csv'))}
print(n['2019-20'], n['2025-26'], max((float(x['any_exemption_pct']),y) for y,x in n.items() if x['any_exemption_pct']))
r=list(csv.DictReader(open('data/kindergarten-vaccination.csv')))
s=lambda yr,v,d: [(x['geography'],float(x['coverage_pct'])) for x in r if x['school_year']==yr and x['vaccine']==v and x['dose']==d and x['coverage_pct'] and x['geography_type']=='state' and '-' not in x['geography'] and x['geography']!='District of Columbia']
for yr in ('2019-20','2025-26'): m=s(yr,'MMR','required doses'); print(yr,len(m),sum(v>=95 for _,v in m))
e=sorted(s('2025-26','Exemption','Any Exemption'),key=lambda t:-t[1]); print(e[:4], [g for g,v in e if v<=0.1])
PY
```

Expected: 2019-20 MMR 95.2, any exemption 2.5; 2025-26 MMR 92.4, any 4.2 (record), non-medical 4.0. MMR at or above 95%: 20 of 48 states in 2019-20, 10 of 48 in 2025-26. 2025-26 exemptions: Idaho 17.5, Utah 12.7, Oregon 11.0, Arizona 10.6; 0.1 in California, New York, West Virginia (West Virginia flagged < 0.1).
