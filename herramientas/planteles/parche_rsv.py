# La reserva de Mi club: estilos (la lógica y la pantalla están en micantera.js). Se corre después de parche_partidas.py.
R='/home/claude/scripts/';F='/home/claude/master-futbol/index.html'
s=open(F).read();i=s.index("</style>");s=s[:i]+open(R+'mireserva.css').read()+s[i:];open(F,'w').write(s);print('reserva ok')
