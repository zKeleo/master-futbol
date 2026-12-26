# Resumen de mide_renueva.py. python3 ve_renueva.py carpeta
import glob,re,sys
for f in sorted(glob.glob(sys.argv[1]+'/*.log')):
    L=[l for l in open(f) if re.match(r'20\d\d',l)];T=''.join(L);n=len(L)or 1;g=lambda p:[float(x) for x in re.findall(p,T)]
    print(f.split('/')[-1],n,'imp/año',round(sum(g(r'imp (\d+)'))/n,1),'otro',sum(g(r'arreglaron (\d+)')),'cláusulas',T.count('cláusula ['),'idos',sum(len(re.findall(r"\d a ",l.split('idos')[1])) for l in L),'niv',g(r'niv ([\d.]+)')[::3],'veces',g(r'veces ([\d.]+)')[::3],'plata',g(r'plata (-?[\d.]+)')[::2],[l.strip() for l in open(f) if 'errores' in l])
