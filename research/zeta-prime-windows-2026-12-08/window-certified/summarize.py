"""Summarize exact scaled intervals; optional comparison with the earlier numerical replay."""
import argparse,json
from decimal import Decimal as D, localcontext
from pathlib import Path
import windows_exact as w
p=argparse.ArgumentParser();p.add_argument('--records',type=Path,required=True);p.add_argument('--previous',type=Path,required=True);a=p.parse_args()
rows=[json.loads(f.read_text()) for f in sorted(a.records.glob('scale-*.json'),key=lambda f:int(f.stem.split('-')[1]))]
assert [r['j'] for r in rows]==list(range(10,23))
with localcontext() as c:
 c.prec=70;s=D(w.B);old=json.loads(a.previous.read_text());m={r['j']:r for r in old['rows']};out=[];J=(0,0)
 for r in rows:
  assert r['scale']==str(w.B) and r['version']==w.VERSION
  a,b=map(int,r['J']);d,e=map(int,r['diagonal']);assert 0<=a<=b and 0<d<=e;J=w.add(J,(a,b));v=D(a+b)/(2*s);diag=D(d+e)/(2*s);width=D(b-a)/s
  out.append({'j':r['j'],'segments':r['segments'],'J_midpoint':str(v),'J_interval_width':str(width),'diagonal_midpoint':str(diag),'previous_numeric_abs_difference':str(abs(v-D(str(m[r['j']]['error_integral_dx_over_x2'])))),'suppression_fraction':str(1-v/diag)})
 avg=w.div(J,w.rat(len(rows)));logavg=w.div(avg,w.LOG2)
 result={'scope':'integer interval enclosures; previous replay numerical', 'scales':len(rows),'segments_total':sum(r['segments'] for r in rows),'rows':out,'mean_octave':list(map(str,avg)),'log_normalized_mean':list(map(str,logavg)),'scale':str(w.B),'max_width':str(max(D(r['J_interval_width']) for r in out)),'max_previous_numeric_difference':str(max(D(r['previous_numeric_abs_difference']) for r in out))}
 print(json.dumps(result,indent=2))
