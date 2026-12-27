import re
s=open('/home/user/kartun-kisah/engine/warga.js').read(); i=s.index('export const KERJA'); print(sorted(set(re.findall(r"\n  (\w+)(?:\(|:)",s[i:s.index('\n};',i)]))))
