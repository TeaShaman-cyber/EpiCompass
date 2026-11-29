"""Independent offline counterexamples. No provider calls."""
from epicompass.belief import Believer
from epicompass import selection
from epicompass.session import EpiSession
from unittest.mock import patch
import math
for name,raw in [('missing','{"beliefs":{"H1":0.1}}'),('infinite','{"beliefs":{"H1":1e309,"H2":1}}'),('negative','{"beliefs":{"H1":-1,"H2":1}}')]:
    b=Believer._parse(raw,['H1','H2'])
    print(name,repr(b),'finite',all(math.isfinite(x) for x in b.values()) if b else None)
class Domain:
    def key(self,artifact):return artifact
    def n_params(self,artifact):return 0
s=EpiSession(Domain(),model=None)
for raw in ['{"choice":1.9}','{"choice":true}','invalid']:
    with patch.object(selection,'call',return_value=(raw,{'total_tokens':123})):
        print('selection',raw,selection.choose(s.st,s.d,['A','B'],'stub'))
