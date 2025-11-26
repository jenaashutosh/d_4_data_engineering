from pygrok import Grok

g = Grok('%{SPACE}%{DATA:name}%{SPACE},%{SPACE}%{INT:age},%{SPACE}%{NOTSPACE:place}')
log = 'Debasish Patra, 39,Bangalore'
print(g.match(log))