#!/usr/bin/env python3
"""Saca jugadas reales para "Mi jugador" (Master Fútbol) de SkillCorner Open Data (MIT).

Pasos (se pueden correr por separado):
  python3 -I saca_jugadas.py baja        baja los partidos a datos/
  python3 -I saca_jugadas.py prepara     pasa el tracking a npz livianos (uno por vez)
  python3 -I saca_jugadas.py candidatos  busca, filtra por calidad y guarda datos/candidatos.json
  python3 -I saca_jugadas.py arma        toma las de la tabla ELEGIDAS y escribe reales.json
  python3 -I saca_jugadas.py hoja        dibuja hoja.png
Sin argumentos hace todo.

Coordenadas de salida: metros, arco de la acción en x=0, cancha hacia x negativo,
y positivo a la izquierda del que ataca. Cancha llevada a 105x68. 10 cuadros por segundo.
"""
import collections, csv, json, os, subprocess, sys
import numpy as np

AQUI = '/home/claude/mocap/jugadas'
DAT = AQUI + '/datos'
RAW = 'https://raw.githubusercontent.com/SkillCorner/opendata/master/data'
LFS = 'https://media.githubusercontent.com/media/SkillCorner/opendata/master/data'
T0, DESPUES = 10, 50            # 1 s antes, hasta 5 s después
VMAX = 9.5                      # m/s, tope humano
ROL = {'GK': 'golero', 'CB': 'zaguero', 'LCB': 'zaguero', 'RCB': 'zaguero', 'LB': 'lateral izquierdo',
       'RB': 'lateral derecho', 'LWB': 'carrilero izquierdo', 'RWB': 'carrilero derecho', 'DM': 'volante central',
       'LDM': 'volante central', 'RDM': 'volante central', 'AM': 'enganche', 'LM': 'volante izquierdo',
       'RM': 'volante derecho', 'LW': 'extremo izquierdo', 'RW': 'extremo derecho', 'CF': 'delantero',
       'LF': 'delantero', 'RF': 'delantero'}


# ---------------------------------------------------------------- bajar y preparar
def curl(url, dst):
    if not os.path.exists(dst):
        subprocess.run(['curl', '-sSfL', url, '-o', dst], check=True)


def partidos():
    return [str(m['id']) for m in json.load(open(DAT + '/matches.json'))]


def baja():
    os.makedirs(DAT + '/npz', exist_ok=True)
    curl(RAW + '/matches.json', DAT + '/matches.json')
    for i in partidos():
        for s in ('match.json', 'dynamic_events.csv', 'phases_of_play.csv'):
            curl(f'{RAW}/matches/{i}/{i}_{s}', f'{DAT}/{i}_{s}')
        t = f'{DAT}/{i}_t.jsonl'
        if os.path.exists(f'{DAT}/npz/{i}.npz'):
            continue
        curl(f'{RAW}/matches/{i}/{i}_tracking_extrapolated.jsonl', t)
        if os.path.getsize(t) < 1000:       # vino el puntero de Git LFS
            os.remove(t)
            curl(f'{LFS}/matches/{i}/{i}_tracking_extrapolated.jsonl', t)


def prepara():
    for i in partidos():
        out = f'{DAT}/npz/{i}.npz'
        if os.path.exists(out):
            continue
        ids = [p['id'] for p in json.load(open(f'{DAT}/{i}_match.json'))['players']]
        ix = {p: k for k, p in enumerate(ids)}
        f = f'{DAT}/{i}_t.jsonl'
        n = sum(1 for _ in open(f))
        P = np.full((n, len(ids), 2), np.nan, np.float32); D = np.zeros((n, len(ids)), bool)
        B = np.full((n, 3), np.nan, np.float32); BD = np.zeros(n, bool)
        F = np.zeros(n, int); per = np.zeros(n, int); T = np.zeros(n)
        for k, l in enumerate(open(f)):
            d = json.loads(l); F[k] = d['frame']; per[k] = d['period'] or 0
            if d['timestamp']:
                h, m, s = d['timestamp'].split(':'); T[k] = int(h) * 60 + int(m) + float(s) / 60
            b = d['ball_data']
            if b and b.get('x') is not None:
                B[k] = b['x'], b['y'], np.nan if b['z'] is None else b['z']; BD[k] = bool(b['is_detected'])
            for p in d['player_data']:
                j = ix.get(p['player_id'])
                if j is not None:
                    P[k, j] = p['x'], p['y']; D[k, j] = p['is_detected']
        np.savez(out, P=P, D=D, B=B, BD=BD, F=F, per=per, T=T, ids=np.array(ids))


class Partido:
    def __init__(s, i):
        z = np.load(f'{DAT}/npz/{i}.npz'); s.i = i
        s.P, s.D, s.B, s.BD, s.per, s.T = z['P'], z['D'], z['B'], z['BD'], z['per'], z['T']
        s.ids = [int(k) for k in z['ids']]; off = int(z['F'][0])
        m = json.load(open(f'{DAT}/{i}_match.json')); s.L, s.W = m['pitch_length'], m['pitch_width']
        s.eq = np.array([p['team_id'] for p in m['players']])
        pos = [p['player_role']['acronym'] for p in m['players']]
        ev = list(csv.DictReader(open(f'{DAT}/{i}_dynamic_events.csv')))
        # a los suplentes el puesto se lo sacamos de los eventos
        c = collections.defaultdict(collections.Counter)
        for r in ev:
            if r['player_position']: c[int(r['player_id'])][r['player_position']] += 1
        for k, p in enumerate(s.ids):
            if pos[k] not in ROL: pos[k] = c[p].most_common(1)[0][0] if c[p] else 'SUB'
        s.pos = pos; s.ev = []
        for r in ev:
            if r['event_type'] != 'player_possession' or int(r['player_id']) not in s.ids: continue
            r['j'] = s.ids.index(int(r['player_id'])); r['a'] = int(r['frame_start']) - off; r['b'] = int(r['frame_end']) - off
            r['s'] = 1 if r['attacking_side'] == 'left_to_right' else -1
            t = r['player_targeted_id']; r['tj'] = s.ids.index(int(t)) if t and int(t) in s.ids else None
            s.ev.append(r)
        s.ev.sort(key=lambda r: (r['a'], r['b']))
        for k, r in enumerate(s.ev): r['k'] = k

    def cancha(s, q, sg):
        """de coordenadas SkillCorner a las del juego (sg = sentido del que ataca)"""
        q = q.astype(float).copy()
        q[..., 0] = q[..., 0] * sg * 105 / s.L - 52.5
        q[..., 1] = q[..., 1] * sg * 68 / s.W
        return q


# ---------------------------------------------------------------- suavizado
def savgol(x, w=9, g=2):
    """Savitzky-Golay con bordes ajustados por polinomio (sin scipy)"""
    n = len(x); h = w // 2; out = np.empty_like(x)
    for i in range(n):
        a = max(0, min(i - h, n - w)); t = np.arange(a, a + w) - i
        out[i] = np.linalg.pinv(np.vander(t, g + 1))[-1] @ x[a:a + w]
    return out


def tapa(x):
    """interpola huecos"""
    x = x.copy(); t = np.arange(len(x))
    for c in range(x.shape[1]):
        ok = np.isfinite(x[:, c])
        if ok.any(): x[:, c] = np.interp(t, t[ok], x[ok, c])
    return x


def vel(x):
    return np.hypot(*np.diff(x[:, :2], axis=0).T) * 10


def racha(v):
    """largo de la racha más larga de True"""
    m = c = 0
    for q in v:
        c = c + 1 if q else 0; m = max(m, c)
    return m


# ---------------------------------------------------------------- armar un tramo y medir calidad
def tramo(p, t, e, sg, con, yo, fin=None):
    """devuelve (jugada, medidas) o (None, motivo). e = evento de posesión de 'con'"""
    motivo = ''
    for d in ([fin] if fin else (50, 45, 40, 35)):
        r = _tramo(p, t, e, sg, con, yo, d)
        if r[0]: return r
        motivo = motivo or r[1]
    return None, motivo


def _tramo(p, t, e, sg, con, yo, des):
    a, b = t - T0, t + des + 1
    if a < 5 or b + 5 > len(p.P) or p.per[a] != p.per[b - 1]: return None, 'borde'
    w = slice(a, b)
    if not np.isfinite(p.B[w, 0]).all(): return None, 'pelota falta'
    bd = p.BD[w]
    if bd.mean() < .75 or racha(~bd) > 9 or not bd[T0 - 3:T0 + 12].mean() > .85: return None, 'pelota estimada'
    pel = p.cancha(tapa(p.B[w]), sg)
    if vel(pel).max() > 38: return None, 'pelota salta'
    act = np.isfinite(p.P[w, :, 0])
    if (act.any(0) & ~act.all(0)).any(): return None, 'cambio de jugadores'
    J = np.where(act.all(0))[0]
    ata, dfe = p.eq[con], None
    cnt = collections.Counter(p.eq[J].tolist())
    if len(cnt) != 2 or min(cnt.values()) < 10 or max(cnt.values()) > 11: return None, 'equipos'
    Q = p.cancha(p.P[w][:, J], sg); D = p.D[w][:, J]
    S = np.stack([savgol(Q[:, k]) for k in range(len(J))], 1)
    # golero que defiende el arco x=0
    g = [k for k, j in enumerate(J) if p.eq[j] != ata and p.pos[j] == 'GK']
    if len(g) != 1: return None, 'sin golero'
    g = g[0]
    if S[:, g, 0].min() < -28 or S[T0, g, 0] < -22: return None, 'golero lejos'
    kc, ky = list(J).index(con), list(J).index(yo)
    dp = np.hypot(*(S - pel[:, None, :2]).transpose(2, 0, 1))
    med = {'pel': bd.mean(), 'con': D[:, kc].mean(), 'yo': D[:, ky].mean(), 'gol': D[:, g].mean()}
    cerca = dp < 15
    med['cerca'] = D[cerca].mean()
    med['t0'] = D[T0][dp[T0] < 20].mean()
    if med['con'] < .85 or med['yo'] < .85: return None, 'protagonista estimado'
    if med['cerca'] < .85 or med['t0'] < .85: return None, 'vecinos estimados'
    med['dist'] = float(dp[T0, kc])
    # quiénes entran en escena
    dg = np.hypot(S[..., 0], S[..., 1]).min(0)
    en = (dg < 41) | (dp.min(0) < 16) | (np.arange(len(J)) == ky) | (np.arange(len(J)) == kc)
    med['todos'] = D[:, en].mean()
    K = np.where(en)[0]
    v = np.array([vel(S[:, k]).max() for k in K])
    if v.max() > 9.9: return None, 'velocidad'
    med['vmax'] = float(v.max())
    # saltos: el suavizado no se puede alejar mucho del dato
    if np.hypot(*(S - Q)[:, K].transpose(2, 0, 1)).max() > .9: return None, 'saltos'
    ac = np.hypot(*np.diff(S[:, K], 2, axis=0).transpose(2, 0, 1)) * 100
    if np.percentile(ac, 99.5) > 14: return None, 'temblor'
    med['fin'] = des
    return dict(J=J, K=K, S=S, D=D, pel=pel, g=g, kc=kc, ky=ky, sg=sg, dp=dp), med


# ---------------------------------------------------------------- qué pasó
def remate(p, e):
    """resultado de un remate: gol / afuera / atajado / tapado / None si no se sabe, y cuadro del desenlace"""
    b = e['b']; q = p.cancha(p.B[b:b + 45], e['s'])
    cruza = np.where(q[:, 0] > 0)[0]
    kx = int(cruza[0]) if len(cruza) else None
    ja = np.isfinite(p.P[b, :, 0]); rival = np.where(ja & (p.eq != p.eq[e['j']]))[0]
    if e['game_interruption_after'] == 'goal_for' : return 'gol', b + (kx if kx is not None else 15)
    if e['game_interruption_after'] in ('free_kick_against', 'penalty_for', 'free_kick_for'): return None, b
    # saque de arco = no la tocó ninguno del que defiende
    if e['game_interruption_after'] == 'goal_kick_against': return 'afuera', b + (kx or 15)
    # primer quiebre de la trayectoria con un rival al lado
    v = np.diff(q[:, :2], axis=0)
    for k in range(3, min(len(v) - 2, 30)):
        if kx is not None and k >= kx: break
        u, w = v[k - 2], v[k + 1]; nu, nw = np.hypot(*u), np.hypot(*w)
        if nu < .5: continue
        if u @ w / (nu * nw + 1e-6) < .85 or nw < .45 * nu:
            d = np.hypot(*(p.cancha(p.P[b + k, rival], e['s']) - q[k, :2]).T); m = int(np.nanargmin(d))
            if d[m] < 2.6:
                return ('atajado' if p.pos[rival[m]] == 'GK' else 'tapado'), b + k
    for r in p.ev[e['k'] + 1:e['k'] + 3]:
        if r['a'] - b < 25 and p.pos[r['j']] == 'GK' and r['j'] in rival: return 'atajado', r['a']
    return None, b


def cadena(p, e, t1):
    """posesiones desde e hasta t1, en corto, para entender la jugada"""
    out = []
    for r in p.ev[e['k']:e['k'] + 9]:
        if r['a'] > t1: break
        m = p.eq[r['j']] == p.eq[e['j']]
        x, y = p.cancha(p.B[min(r['b'], len(p.B) - 1), :2], e['s'])
        q = r['end_type']
        if q == 'shot': q = 'remate:' + str(remate(p, r)[0])
        if q == 'pass': q = ('centro/alto' if r['high_pass'] == 'True' else 'pase') + ':' + r['pass_outcome'][:5]
        out.append(f"{'A' if m else 'D'}-{p.pos[r['j']]}@{x:.0f},{y:.0f} t{(r['a']-e['b'])/10:+.1f}/{(r['b']-e['b'])/10:+.1f} {r['start_type'][:9]}>{q}"
                   + (' cabeza' if r['is_header'] == 'True' else '') + (' [' + r['game_interruption_after'] + ']' if r['game_interruption_after'] else ''))
    return out


# ---------------------------------------------------------------- clasificación
def clasifica(p, e):
    """da [(puesto, tipo)] posibles para una posesión"""
    if not e['x_end'] or e['fully_extrapolated'] == 'True': return []
    x, y = p.cancha(p.P[e['b'], e['j']], e['s']); fin = e['end_type']; out = []
    lado = 'izquierda' if y > 0 else 'derecha'; T = lambda k: e[k] == 'True'
    tx = ty = None
    if fin == 'pass' and e['player_targeted_x_reception']:
        tx = float(e['player_targeted_x_reception']) * 105 / p.L - 52.5; ty = float(e['player_targeted_y_reception']) * 68 / p.W
    dist = np.hypot(x, y); contra = e['team_in_possession_phase_type'] in ('quick_break', 'transition')
    q = p.cancha(p.P[e['b']], e['s']); riv = np.isfinite(q[:, 0]) & (p.eq != p.eq[e['j']]) & np.array([k != 'GK' for k in p.pos])
    # rivales de campo en el triángulo pelota-palos
    sol = sum(1 for r in q[riv] if r[0] > x and abs(r[1] - y * r[0] / (x - 1e-6)) < 2 + 3.0 * (1 - abs(r[0] / (x - 1e-6))))
    dur = e['b'] - e['a']; ant = p.ev[e['k'] - 1] if e['k'] else None
    prev = [r for r in p.ev[max(0, e['k'] - 5):e['k']] if e['a'] - r['b'] < 45]
    reb = any(r['end_type'] == 'shot' for r in prev)
    corner = any(r['start_type'].startswith('corner') for r in prev + [e]) or any(r['game_interruption_before'].startswith('corner') for r in prev + [e])
    cen = ant is not None and ant['end_type'] == 'pass' and p.eq[ant['j']] == p.eq[e['j']] and (e['a'] - ant['b']) < 25 and \
        abs(p.cancha(p.B[ant['b'], :2], e['s'])[1]) > 16 and p.cancha(p.B[ant['b'], :2], e['s'])[0] > -30
    e['cen'] = cen
    if fin == 'shot':
        r, _ = remate(p, e)
        if r is None: return []
        if reb: tp = 'rebote en el área'
        elif corner: tp = 'pelota viva tras córner'
        elif cen and dur <= 4: tp = 'cabezazo tras centro' if T('is_header') else 'llega al centro'
        elif dist > 19: tp = 'remate de afuera'
        elif sol == 0 and abs(y) < 13: tp = 'mano a mano'
        elif contra: tp = 'contragolpe y remate'
        elif abs(y) > 8: tp = 'remate cruzado por ' + lado
        else: tp = 'remate en el área'
        out += [('golero', tp)]
        if dur >= 3 or reb or cen: out += [('delantero', tp)]
        if dist > 21 and dur >= 4: out += [('volante', 'remate desde lejos')]
    if fin == 'pass' and dur >= 4 and tx is not None and p.pos[e['j']] != 'GK':
        d = np.hypot(tx - x, ty - y); area = tx > -17 and abs(ty) < 20
        if x > -30:
            if contra: out += [('delantero', 'contragolpe')]
            if abs(y) > 17 and area and abs(ty) < 13:
                out += [('delantero', f'centro desde la {lado}')]
            elif x > -13 and tx < x - 3: out += [('delantero', f'desborde y pase atrás por {lado}')]
            elif area and T('pass_ahead'): out += [('delantero', 'pase adentro del área')]
            elif x > -26 and tx < x - 4 and abs(y) < 14: out += [('delantero', 'aguanta de espaldas y descarga')]
            if corner: out += [('delantero', 'córner jugado corto')]
        if -62 < x < -22 and abs(y) < 28:
            if T('last_line_break') and T('pass_ahead'): out += [('volante', 'pase filtrado' if e['high_pass'] != 'True' else 'pelotazo a la espalda')]
            elif abs(ty - y) > 26: out += [('volante', 'cambio de frente')]
            elif e['start_type'] in ('recovery', 'pass_interception') and T('pass_ahead'): out += [('volante', 'recupera y sale rápido')]
            elif contra: out += [('volante', 'contragolpe por el medio')]
            elif e['start_type'].startswith('throw_in'): out += [('volante', 'recibe de un lateral')]
            elif float(e['distance_covered'] or 0) > 11: out += [('volante', 'conduce y suelta')]
            elif abs(ty) > 20 and abs(y) < 14: out += [('volante', 'abre a la banda')]
            elif T('second_last_line_break'): out += [('volante', 'pase entre líneas')]
    if fin in ('possession_loss', 'foul_suffered') and dur >= 6:
        if x > -26: out += [('delantero', 'encara en el uno contra uno')]
        elif x > -55: out += [('volante', 'apretado en el medio')]
    # lo mismo visto desde el que defiende
    if x > -42 and dur >= 9 and p.pos[e['j']] != 'GK':
        if contra: tp = 'contragolpe rival'
        elif corner: tp = 'segunda jugada de un córner rival'
        elif e['start_type'].startswith('throw_in'): tp = 'rival recibe de un lateral'
        elif fin == 'shot': tp = 'rival arma el remate'
        elif abs(y) > 17: tp = f'rival encara por su {lado}'
        elif T('last_line_break'): tp = 'rival mete el pase a la espalda'
        elif x > -17: tp = 'rival adentro del área'
        else: tp = 'rival conduce por el medio'
        out += [('defensa', tp)]
    # centro visto por el golero
    if fin == 'pass' and tx is not None and abs(y) > 15 and x > -32 and tx > -14 and abs(ty) < 10 and dur >= 3:
        out += [('golero', f'centro desde su {"derecha" if y > 0 else "izquierda"}')]
    if fin == 'pass' and T('last_line_break') and tx is not None and tx > -25 and abs(ty) < 16 and abs(y) < 17 and x < -20:
        out += [('golero', 'pelota a la espalda de la defensa')]
    return out


def momento(p, e, puesto):
    """elige t0 (cuadro donde se congela) y quién es 'yo'"""
    con = e['j']; sg = e['s']; a, b = e['a'], e['b']
    atras = {'delantero': 6, 'volante': 7, 'golero': 5, 'defensa': 11}[puesto]
    mejor = None
    for t in sorted(range(max(a, b - atras - 5), b + 1), key=lambda t: abs(t - (b - atras))):
        d = np.hypot(*(p.P[t, con] - p.B[t, :2]))
        if not d <= 1.45: continue
        yo = con
        if puesto in ('golero', 'defensa'):
            q = p.cancha(p.P[t], sg); c = q[con]; dfe = np.isfinite(q[:, 0]) & (p.eq != p.eq[con])
            gk = np.array([k == 'GK' for k in p.pos])
            if puesto == 'golero':
                k = np.where(dfe & gk)[0]
                if len(k) != 1: return None
                yo = int(k[0])
            else:
                dd = np.where(dfe & ~gk, np.hypot(*(q - c).T), 99); yo = int(dd.argmin())
                # que haya decisión para tomar: ni encima ni lejísimos, y del lado del arco
                if not 1.3 < dd[yo] < 8 or q[yo, 0] < c[0] - 2.0: continue
        return t, con, yo
    return None


def candidatos():
    tot = collections.Counter(); C = []
    for i in partidos():
        p = Partido(i)
        for e in p.ev:
            for puesto, tipo in clasifica(p, e):
                m = momento(p, e, puesto)
                if m is None and tipo in ('rebote en el área', 'llega al centro', 'cabezazo tras centro', 'pelota viva tras córner'):
                    # de primera: la pelota le está llegando
                    m = (max(e['a'], e['b'] - 1) - 2, e['j'], None)
                    if puesto == 'golero':
                        k = [j for j in range(len(p.ids)) if p.pos[j] == 'GK' and p.eq[j] != p.eq[e['j']] and np.isfinite(p.P[m[0], j, 0])]
                        if len(k) != 1: continue
                        m = (m[0], m[1], k[0])
                    else: m = (m[0], m[1], e['j'])
                if m is None: tot[puesto, 'sin momento'] += 1; continue
                t, con, yo = m
                r, med = tramo(p, t, e, e['s'], con, yo)
                if r is None: tot[puesto, med] += 1; continue
                gmin = .8 if puesto == 'golero' else .5
                if med['gol'] < gmin: tot[puesto, 'golero estimado'] += 1; continue
                tot[puesto, 'OK'] += 1
                res = e['end_type']
                if res == 'shot': res = remate(p, e)[0]
                x, y = r['pel'][T0, :2]
                C.append(dict(partido=int(i), t=int(t), k=e['k'], puesto=puesto, tipo=tipo, res=res, x=round(x, 1), y=round(y, 1),
                              yo=int(yo), con=int(con), min=int(p.T[t]) + 1, med={k: round(float(v), 2) for k, v in med.items()},
                              cad=cadena(p, e, t + med['fin'])))
        print(i, len(C), flush=True)
    for k, v in sorted(tot.items()): print(k, v)
    print(collections.Counter((c['puesto'], c['tipo']) for c in C))
    json.dump(C, open(DAT + '/candidatos.json', 'w'))


# ---------------------------------------------------------------- salida
def rol(p, j):
    return ROL.get(p.pos[j], 'jugador')


def convierte(p, c):
    """de candidato/elegida a la forma de reales.json"""
    e = p.ev[c['k']]; r, med = tramo(p, c['t'], e, e['s'], c['con'], c['yo'], c.get('fin'))
    if r is None: raise SystemExit(f'{c} ya no pasa el filtro: {med}')
    yo_ataca = c['puesto'] in ('delantero', 'volante'); ata = p.eq[c['con']]
    S = r['S'].copy()
    # tope de velocidad: si se pasa apenas de VMAX, se recorta el paso
    for k in range(1, len(S)):
        d = S[k] - S[k - 1]; n = np.hypot(*d.T); f = np.minimum(1, VMAX / 10 / np.maximum(n, 1e-6))
        S[k] = S[k - 1] + d * f[:, None]
    orden = sorted(r['K'], key=lambda k: (p.eq[r['J'][k]] != ata, p.pos[r['J'][k]] != 'GK', r['dp'][T0, k]))
    jug = []
    for k in orden:
        j = r['J'][k]
        jug.append(dict(eq='n' if (p.eq[j] == ata) == yo_ataca else 'r', arq=int(p.pos[j] == 'GK'), rol=rol(p, j),
                        det=round(float(r['D'][:, k].mean()), 2), xy=[[round(float(a), 1) + 0.0 for a in q] for q in S[:, k]]))
    z = np.clip(tapa(p.B[c['t'] - T0:c['t'] + med['fin'] + 1])[:, 2], 0, None)
    pel = [[round(float(a), 1) + 0.0 for a in (q[0], q[1], h)] for q, h in zip(r['pel'], z)]
    return dict(id=c.get('id', '?'), puesto=c['puesto'], tipo=c['tipo'], partido=c['partido'], min=c['min'], dir=1, fps=10, t0=T0,
                yo=orden.index(r['ky']), con=orden.index(r['kc']), sale=int(np.clip(T0 + e['b'] - c['t'], T0, len(pel) - 1)),
                jug=jug, pel=pel, que_paso=c.get('que_paso', c.get('res')), nota=c.get('nota', ''))


def dibuja(js, out, cols=7, esc=6.2):
    """cada jugada desde arriba, el arco arriba; círculos = posición en t0; estela fina = 1 s antes, gruesa = después"""
    from PIL import Image, ImageDraw, ImageFont
    fnt = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s)
    w, h = int(70 * esc), int(64 * esc) + 38; fil = -(-len(js) // cols); A = 2
    im = Image.new('RGB', (w * cols * A, h * fil * A), '#10241a'); d = ImageDraw.Draw(im)
    f1, f2 = fnt(13 * A), fnt(10 * A)
    for n, j in enumerate(js):
        ox, oy = (n % cols) * w * A, (n // cols) * h * A
        P = lambda q: (ox + (35 - q[1]) * esc * A, oy + (38 + (3.5 - q[0]) * esc) * A)
        L = lambda pts, c, g=1: d.line([P(q) for q in pts], fill=c, width=g * A)
        d.rectangle([ox + 3, oy + 3, ox + w * A - 4, oy + h * A - 4], fill='#1d4d33')
        ln = '#5f8f75'
        L([(-60, 34), (0, 34), (0, -34), (-60, -34)], ln); L([(-52.5, 34), (-52.5, -34)], ln)
        L([(0, 20.16), (-16.5, 20.16), (-16.5, -20.16), (0, -20.16)], ln); L([(0, 9.16), (-5.5, 9.16), (-5.5, -9.16), (0, -9.16)], ln)
        t = np.linspace(-.927, .927, 20); L([(-11 - 9.15 * np.cos(a), 9.15 * np.sin(a)) for a in t], ln)
        L([(0, 3.66), (2, 3.66), (2, -3.66), (0, -3.66)], '#ffffff', 2)
        t0 = j['t0']
        for k, p in enumerate(j['jug']):
            c = '#6ff08a' if p['eq'] == 'n' else '#ffffff'; c2 = '#3f9a5a' if p['eq'] == 'n' else '#a9b8b0'
            L(p['xy'][:t0 + 1], c2); L(p['xy'][t0:], c2, 2)
            x, y = P(p['xy'][t0]); r = 5 * A
            if k == j['yo']: d.ellipse([x - 9 * A, y - 9 * A, x + 9 * A, y + 9 * A], outline='#ffb020', width=2 * A)
            if p['arq']: d.rectangle([x - r, y - r, x + r, y + r], fill=c, outline='#10241a')
            else: d.ellipse([x - r, y - r, x + r, y + r], fill=c, outline='#10241a')
            if k == j['con']: d.ellipse([x - 2 * A, y - 2 * A, x + 2 * A, y + 2 * A], fill='#d02020')
        L(j['pel'][:t0 + 1], '#a08a20'); L(j['pel'][t0:], '#ffe23d', 1)
        for q in j['pel'][t0::5]:
            x, y = P(q); r = (1.6 + min(q[2], 6) * .5) * A; d.ellipse([x - r, y - r, x + r, y + r], outline='#ffe23d', width=A)
        x, y = P(j['pel'][t0]); r = 3 * A; d.ellipse([x - r, y - r, x + r, y + r], fill='#ffe23d', outline='#000000')
        d.text((ox + 9 * A, oy + 5 * A), f"{j['id']}  {j['tipo']}", font=f1, fill='#ffffff')
        d.text((ox + 9 * A, oy + 21 * A), f"{j['puesto']} · {j['que_paso']} · {(len(j['pel']) - 1 - t0) / 10:.1f} s", font=f2, fill='#ffcf6b')
    im.resize((im.width // A, im.height // A), Image.LANCZOS).save(out)


# ---------------------------------------------------------------- elegidas a mano mirando los candidatos
# (id, puesto, partido, nro de posesión, cuadro t0, cuadros después [0 = lo que dé la calidad, hasta 50],
#  tipo, qué hizo el que la tenía, cómo terminó la jugada, nota)
ELEGIDAS = [
    ('d01', 'delantero', 2007448, 352, 21635, 0, 'contragolpe por izquierda', 'pase', 'gol',
     'Condujo por izquierda y la tocó en diagonal para el otro delantero, que entró al área y la metió.'),
    ('d02', 'delantero', 1927964, 128, 5525, 0, 'contragolpe por el medio', 'pase', 'gol',
     'Condujo derecho al arco y abrió a la derecha; el compañero la tocó al medio y fue gol.'),
    ('d03', 'delantero', 1927964, 426, 19836, 0, 'centro bajo desde la derecha', 'centro', 'afuera',
     'Tiró el centro bajo al que entraba; el 9 la controló y la mandó por arriba.'),
    ('d04', 'delantero', 1996436, 735, 55325, 0, 'centro desde la raya, por izquierda', 'centro', 'tapado',
     'Metió el centro alto al segundo palo; un compañero la bajó y el remate se fue desviado al córner.'),
    ('d05', 'delantero', 2006229, 790, 42884, 0, 'de espaldas en el área', 'pase', 'tapado',
     'Aguantó la marca y la descargó atrás para el que venía; el remate pegó en un defensa.'),
    ('d06', 'delantero', 1996435, 559, 28162, 0, 'pase a la espalda de la línea', 'pase', 'gol',
     'La filtró para el extremo que picaba por derecha; pase al medio y gol.'),
    ('d07', 'delantero', 1996435, 438, 20973, 0, 'mano a mano por derecha', 'atajado', 'atajado',
     'Se fue solo y remató, pero el golero salió rápido y se la tapó.'),
    ('d08', 'delantero', 2016236, 829, 60877, 0, 'le queda servida en el área', 'gol', 'gol',
     'Se acomodó cerca del punto del penal y la mandó a guardar.'),
    ('d09', 'delantero', 1899585, 385, 23251, 0, 'remate cruzado por izquierda', 'atajado', 'atajado',
     'Se metió al área y le pegó cruzado; el golero la sacó.'),
    ('d10', 'delantero', 2007448, 42, 2578, 0, 'remate de afuera por izquierda', 'atajado', 'atajado',
     'Se la acomodó y le pegó desde el pico del área; el golero la agarró.'),
    ('d11', 'delantero', 2007721, 789, 43267, 0, 'cabezazo tras centro', 'gol', 'gol',
     'Le ganó a la marca y la mandó a guardar de cabeza.'),
    ('d12', 'delantero', 1986691, 495, 30419, 0, 'rebote en el área', 'tapado', 'tapado',
     'Le cayó el rebote y le pegó de primera; lo tapó un defensa y la despejaron.'),
    ('d13', 'delantero', 1886347, 729, 38117, 0, 'córner jugado corto', 'centro', 'afuera',
     'La recibió corta contra la raya y la tiró atrás, al borde del área; el remate se fue por arriba.'),
    ('d14', 'delantero', 1899585, 199, 9460, 0, 'desborde y pase atrás por derecha', 'pase', 'tapado',
     'Llegó al fondo y la tocó atrás; la jugaron de primera y el remate lo taparon.'),
    ('d15', 'delantero', 2011166, 710, 65633, 0, 'llega de atrás y le pega de primera', 'afuera', 'afuera',
     'Le quedó en el borde del área y le pegó de primera; se fue desviada.'),
    ('d16', 'delantero', 1986691, 518, 31887, 0, 'encara en la puerta del área', 'falta', 'falta',
     'Encaró para adentro y lo bajaron en la puerta del área.'),
    ('v01', 'volante', 1953632, 257, 12162, 0, 'defensa parada, busca un hueco', 'pase', 'sigue',
     'Con todos atrás de la pelota, la jugó por afuera, a la derecha.'),
    ('v02', 'volante', 1959846, 831, 51145, 0, 'cambio de frente', 'pase', 'sigue',
     'La cruzó larga de derecha a izquierda, a la espalda del lateral.'),
    ('v03', 'volante', 1986691, 152, 8676, 70, 'contragolpe, cruza la pelota', 'pase', 'atajado',
     'Condujo por izquierda y la cruzó al que subía solo por derecha, que terminó rematando.'),
    ('v04', 'volante', 1996435, 339, 14887, 53, 'sale en contra por derecha', 'pase', 'afuera',
     'Condujo varios metros y la tocó al medio; el compañero remató de lejos y se fue afuera.'),
    ('v05', 'volante', 2010085, 205, 13815, 54, 'conduce y juega entre líneas', 'pase', 'afuera',
     'Subió con la pelota y la metió al borde del área; pared y remate afuera.'),
    ('v06', 'volante', 2017461, 201, 13897, 54, 'roba y arranca', 'pase', 'afuera',
     'La robó, condujo y la tocó al medio; el que llegaba le pegó de lejos y se fue afuera.'),
    ('v07', 'volante', 1986691, 125, 7316, 54, 'contragolpe largo por derecha', 'pase', 'afuera',
     'Condujo y habilitó por derecha; el 9 se cerró y la tiró afuera.'),
    ('v08', 'volante', 2006229, 953, 56574, 0, 'pase entre líneas por izquierda', 'pase', 'sigue',
     'La metió entre líneas para el 9, que abrió para el carrilero.'),
    ('v09', 'volante', 2006229, 266, 15581, 0, 'pase a la espalda, el 9 se va solo', 'pase', 'quite',
     'La mandó larga y rastrera a la espalda de los zagueros; el 9 encaró solo y el golero lo achicó.'),
    ('v10', 'volante', 1996435, 876, 48688, 0, 'pase filtrado al área', 'pase', 'afuera',
     'La filtró entre los zagueros para el volante que picaba; el remate se fue afuera.'),
    ('v11', 'volante', 2007721, 280, 15634, 0, 'recibe de un lateral y gira', 'pase', 'tapado',
     'Giró y abrió a la izquierda para el carrilero; el remate lo taparon.'),
    ('v12', 'volante', 2017461, 608, 56600, 0, 'lateral por izquierda, busca la raya', 'pase', 'sigue',
     'La metió por adentro del lateral rival para el que picaba hasta el fondo; ahí se la sacaron al córner.'),
    ('v13', 'volante', 1927964, 930, 43139, 0, 'roba con el área llena', 'pase', 'quite',
     'La robó, esperó y abrió para el que picaba por derecha; el centro lo cortaron.'),
    ('v14', 'volante', 2017461, 118, 9327, 0, 'remate desde lejos', 'afuera', 'afuera',
     'Se perfiló y le pegó de más de treinta metros; se fue por arriba.'),
    ('v15', 'volante', 1996435, 851, 47658, 0, 'apretado entre tres', 'quite', 'quite',
     'Quiso salir jugando entre tres y se la sacaron.'),
    ('x01', 'defensa', 2007721, 682, 36219, 0, 'el extremo se viene solo por izquierda', 'afuera', 'afuera',
     'Encaró por izquierda y le pegó cruzado desde lejos; se fue afuera.'),
    ('x02', 'defensa', 2016236, 705, 54644, 54, 'roban y encaran por el medio', 'pase', 'afuera',
     'Condujo hacia adentro y la tocó; dos pases más y el remate se fue por arriba.'),
    ('x03', 'defensa', 1996435, 337, 14491, 65, 'rival encara en el pico del área, por izquierda', 'pase', 'afuera',
     'Enganchó para adentro y la cruzó al otro lado; el que estaba solo se metió al área y remató afuera.'),
    ('x04', 'defensa', 1996435, 510, 25323, 0, 'rival se mete al área por derecha', 'pase', 'tapado',
     'Se metió al área y la tocó al medio; el remate lo tapó un zaguero.'),
    ('x05', 'defensa', 1925299, 852, 48304, 0, 'rival gambetea en la puerta del área', 'quite', 'quite',
     'Quiso meterse gambeteando y se la sacaron.'),
    ('x06', 'defensa', 1925299, 290, 14776, 0, 'rival se perfila para rematar en el área', 'tapado', 'tapado',
     'Se perfiló y le pegó, pero el defensor puso el cuerpo.'),
    ('x07', 'defensa', 2010085, 539, 33183, 0, 'rival arma el remate de afuera', 'tapado', 'atajado',
     'El primer remate lo taparon; le volvió a quedar y el segundo lo atajó el golero.'),
    ('x08', 'defensa', 1959846, 795, 48317, 0, 'contragolpe rival a toda velocidad', 'pase', 'gol',
     'Condujo por el medio, abrió a la derecha y fue gol.'),
    ('x09', 'defensa', 2016236, 469, 31553, 60, 'rival encara por derecha, tres encima', 'quite', 'afuera',
     'Se la cortaron, pero la devolvieron mal y otro rival remató por arriba.'),
    ('x10', 'defensa', 1886347, 902, 50561, 0, 'rival sube suelto por izquierda', 'centro', 'gol',
     'Subió sin marca y tiró el centro; el rechazo quedó corto y la metieron.'),
    ('x11', 'defensa', 1953632, 128, 6042, 0, 'rival encara cerrado por izquierda', 'quite', 'quite',
     'Quiso irse por velocidad; se la puntearon y el zaguero la reventó al lateral.'),
    ('x12', 'defensa', 1996435, 912, 50708, 65, 'triangulan contra la raya, por izquierda', 'pase', 'gol',
     'La tocó y fue a buscar la devolución; se metió en diagonal al área y remató.'),
    ('x13', 'defensa', 1996436, 487, 32128, 0, 'uno contra uno contra la banda izquierda', 'quite', 'quite',
     'Encaró para el fondo y el lateral se la sacó limpia.'),
    ('x14', 'defensa', 2006363, 649, 39104, 0, 'recibe de un lateral y conduce', 'quite', 'quite',
     'Condujo cruzado por el medio hasta que se la cortaron.'),
    ('x15', 'defensa', 1925299, 971, 56737, 0, 'segunda jugada de un córner', 'pase', 'sigue',
     'La recibió cerca del banderín, la tocó atrás y vino el centro pasado al segundo palo.'),
    ('g01', 'golero', 1927964, 12, 480, 0, 'centro atrás desde la derecha', 'centro', 'gol',
     'La tiró atrás al punto del penal y el 9 la metió de primera.'),
    ('g02', 'golero', 2007721, 27, 1600, 0, 'desborde por izquierda', 'centro', 'afuera',
     'La tiró atrás; el que llegaba al borde del área remató afuera.'),
    ('g03', 'golero', 2017461, 802, 69824, 0, 'área llena, la tocan atrás', 'pase', 'afuera',
     'La jugó corta para atrás; terminaron rematando por arriba.'),
    ('g04', 'golero', 2011166, 368, 29492, 0, 'centro pasado desde la derecha', 'centro', 'sigue',
     'El centro cruzó toda el área y se fue largo, por el otro lado.'),
    ('g05', 'golero', 1886347, 560, 29006, 0, 'centro alto desde la izquierda', 'centro', 'despeje',
     'Centro alto al medio; quedó peleada arriba y la despejaron de cabeza.'),
    ('g06', 'golero', 1986691, 897, 57521, 0, 'mano a mano por izquierda', 'gol', 'gol',
     'Encaró al golero y la cruzó al segundo palo.'),
    ('g07', 'golero', 1986691, 324, 18815, 0, 'remate rasante desde la medialuna', 'atajado', 'atajado',
     'Le pegó rasante al medio y el golero la agarró.'),
    ('g08', 'golero', 2006229, 435, 24324, 0, 'mano a mano, para salir a achicar', 'atajado', 'atajado',
     'Se iba solo; el golero salió, se la tapó y la mandó lejos.'),
    ('g09', 'golero', 1925299, 227, 11167, 0, 'contragolpe y remate cruzado', 'afuera', 'afuera',
     'Le pegó cruzado desde la izquierda y se fue ancho, del otro lado.'),
    ('g10', 'golero', 2007448, 490, 31952, 0, 'córner, queda viva en el área chica', 'gol', 'gol',
     'La ganó en el borde del área chica y la metió.'),
    ('g11', 'golero', 2007448, 543, 36097, 0, 'córner con todos encima', 'atajado', 'atajado',
     'La alcanzaron a tocar en el borde del área chica y el golero se quedó con ella.'),
    ('g12', 'golero', 1886347, 651, 33034, 0, 'remate cruzado por derecha', 'afuera', 'afuera',
     'Entró por derecha y le pegó al primer palo; pasó rozando.'),
    ('g13', 'golero', 1986691, 502, 30584, 0, 'remate de afuera, por el medio', 'afuera', 'afuera',
     'Se perfiló en la medialuna y la tiró al lado del palo.'),
    ('g14', 'golero', 1986691, 718, 43819, 0, 'remate de lejos, por derecha', 'afuera', 'afuera',
     'La robó, levantó la cabeza y le pegó de treinta metros; se fue por arriba.'),
]


def quien(p, t, con, puesto):
    """el jugador del usuario: el que la tiene, el golero o el defensor más cercano"""
    if puesto in ('delantero', 'volante'): return con
    q = p.P[t]; dfe = np.isfinite(q[:, 0]) & (p.eq != p.eq[con]); gk = np.array([k == 'GK' for k in p.pos])
    if puesto == 'golero': return int(np.where(dfe & gk)[0][0])
    return int(np.where(dfe & ~gk, np.hypot(*(q - q[con]).T), 99).argmin())


def arma():
    out = {}; pc = {}
    for i, pu, par, k, t, fin, tipo, q, final, nota in sorted(ELEGIDAS, key=lambda e: e[2]):
        if par not in pc: pc.clear(); pc[par] = Partido(par)
        p = pc[par]; e = p.ev[k]; con = e['j']; yo = quien(p, t, con, pu)
        c = dict(id=i, puesto=pu, partido=par, k=k, t=t, tipo=tipo, que_paso=q, nota=nota, con=con, yo=yo, min=int(p.T[t]) + 1)
        if fin:
            r = tramo(p, t, e, e['s'], con, yo, fin)
            if r[0]: c['fin'] = fin
            else: print(i, 'no da', fin, 'cuadros:', r[1])
        j = convierte(p, c); y = j['pel'][T0][1]
        j['lado'] = 'izq' if y > 9 else 'der' if y < -9 else 'medio'; j['final'] = final
        # cuadro del último remate adentro del tramo (o null) y si la pelota medida cruza la línea después
        rem = [T0 + r['b'] - t for r in p.ev[k:k + 9] if r['end_type'] == 'shot' and 0 <= T0 + r['b'] - t < len(j['pel']) - 3]
        j['rem'] = rem[-1] if rem else None
        j['cruza'] = bool(rem) and any(q[0] > 0 for q in j['pel'][rem[-1]:])
        out[i] = j
    js = [out[e[0]] for e in ELEGIDAS]
    with open(AQUI + '/reales.json', 'w') as f:      # una jugada por renglón
        f.write('[\n' + ',\n'.join(json.dumps(j, ensure_ascii=False, separators=(',', ':')) for j in js) + '\n]\n')
    revisa(js)


def revisa(js):
    """control con números de lo que quedó"""
    mal = 0
    for j in js:
        X = np.array([p['xy'] for p in j['jug']]); pel = np.array(j['pel']); n = len(pel); t = j['t0']; av = []
        d = np.hypot(*(X[j['con'], t] - pel[t, :2])); aire = pel[t, 2] > .5
        if d > 1.55: av.append(f'pelota a {d:.1f} m' + (' (en el aire/rebote)' if aire or j['sale'] - t <= 2 else ' MAL'))
        eq = [p['eq'] for p in j['jug']]; nn = eq.count('n')
        if not 3 <= nn <= 11 or eq.count('r') > 11: av.append(f'equipos n={nn} r={eq.count("r")} MAL')
        def_ = 'r' if j['puesto'] in ('delantero', 'volante') else 'n'
        g = [k for k, p in enumerate(j['jug']) if p['arq'] and p['eq'] == def_]
        if len(g) != 1 or np.hypot(*X[g[0], t]) > 22: av.append('golero MAL')
        if any(len(p['xy']) != n for p in j['jug']) or not np.isfinite(X).all() or not np.isfinite(pel).all(): av.append('largo MAL')
        v = np.hypot(*(X[:, 5:] - X[:, :-5]).transpose(2, 0, 1)) / .5
        if v.max() > 9.7: av.append(f'velocidad {v.max():.1f} MAL')
        if (j['jug'][j['yo']]['eq'] != 'n') or (j['puesto'] == 'golero') != bool(j['jug'][j['yo']]['arq']): av.append('yo MAL')
        if (j['jug'][j['con']]['eq'] == 'n') != (def_ == 'r'): av.append('con MAL')
        mal += any('MAL' in a for a in av)
        print(f"{j['id']} {n} cuadros, n={nn} r={eq.count('r')}, golero a {np.hypot(*X[g[0], t]):.1f} m, pelota-con {d:.1f}, yo-con {np.hypot(*(X[j['yo'], t]-X[j['con'], t])):.1f}, vmax {v.max():.1f}, fin ({pel[-1,0]},{pel[-1,1]},{pel[-1,2]})", *av)
    print(len(js), 'jugadas,', mal, 'con problemas', collections.Counter(j['puesto'] for j in js), collections.Counter(j['lado'] for j in js))


def hoja():
    dibuja(json.load(open(AQUI + '/reales.json')), AQUI + '/hoja.png')


if __name__ == '__main__':
    pasos = dict(baja=baja, prepara=prepara, candidatos=candidatos, arma=arma, hoja=hoja)
    for a in sys.argv[1:] or pasos: pasos[a]()
