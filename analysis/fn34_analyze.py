"""Field Note #34: two hands in view, automatic count vs checked by eye.
Inputs (./data): qc_per_second_15days.csv (Field Note #30), qc_per_second_days22-25.csv (Field Note #32),
manual_review_96_seconds.csv (this note)."""
import pandas as pd, numpy as np, os
U=os.environ.get('ODL_DATA','data')
a=pd.read_csv(f'{U}/qc_per_second_15days.csv',dtype={'chunk':str}); b=pd.read_csv(f'{U}/qc_per_second_days22-25.csv',dtype={'chunk':str})
d=pd.concat([a,b[a.columns]]); d=d[d.cond=='bare hands'].copy(); d['usable']=d.usable.astype(str)=='True'
d['hands']=d[['hands_full','hands_lower']].max(axis=1); u=d[d.usable]
print(u.groupby('date').hands.apply(lambda s:round(100*(s==2).mean(),1)))
p2=(u.hands==2).mean(); M=pd.read_csv(f'{U}/manual_review_96_seconds.csv')
r2=(M[M.auto_hands==2].hands_visible_by_eye==2).mean(); r1=(M[M.auto_hands==1].hands_visible_by_eye==2).mean()
print('automatic two-hand share',round(100*p2,1),'checked estimate',round(100*(p2*r2+(1-p2)*r1),1))
