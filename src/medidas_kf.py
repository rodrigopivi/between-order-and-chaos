"""
Medidas del marco de diferenciación sobre señales multicanal (EEG u otras).

K = C · I
  C: complejidad estadística de Rosso (entropía de permutación × desequilibrio
     de Jensen-Shannon). Vale 0 en el orden total y en el desorden total.
  I: integración = 1 - exp(-TC / n_canales), donde TC es la correlación total
     gaussiana entre canales. Vale 0 si los canales son independientes.
F = tasa de diferenciación en bits/s, estimada con la complejidad de
    Lempel-Ziv (LZ76) de cada canal binarizado por su mediana.
E = potencia media de la señal (varianza), solo como referencia de "energía".

Todas las elecciones (orden de permutación, retardo, ventana) se fijan aquí
y deben quedar prerregistradas antes de analizar datos reales.
"""

from itertools import permutations
from math import factorial, log
import numpy as np

ORDEN_PERM = 4        # longitud de los patrones ordinales (d)
RETARDO = 1           # retardo entre muestras del patrón


# ---------- C: complejidad estadística de Rosso ----------

def _distribucion_ordinal(x, d=ORDEN_PERM, tau=RETARDO):
    n = len(x) - (d - 1) * tau
    idx = np.arange(d) * tau + np.arange(n)[:, None]
    patrones = np.argsort(x[idx], axis=1)
    claves = (patrones * (d ** np.arange(d))).sum(axis=1)
    _, cuentas = np.unique(claves, return_counts=True)
    p = np.zeros(factorial(d))
    p[:len(cuentas)] = cuentas / cuentas.sum()
    return p


def _shannon(p):
    p = p[p > 0]
    return -np.sum(p * np.log(p))


def complejidad_estadistica(x, d=ORDEN_PERM, tau=RETARDO):
    """Devuelve (H normalizada, C_JS). C_JS = Q_JS · H."""
    p = _distribucion_ordinal(x, d, tau)
    N = factorial(d)
    u = np.full(N, 1 / N)
    H = _shannon(p) / log(N)
    js = _shannon((p + u) / 2) - _shannon(p) / 2 - _shannon(u) / 2
    q0 = -2 / (((N + 1) / N) * log(N + 1) - 2 * log(2 * N) + log(N))
    return H, q0 * js * H


# ---------- I: integración ----------

def integracion(X):
    """X: canales × muestras. Correlación total gaussiana normalizada a [0, 1)."""
    S = np.cov(X)
    var = np.diag(S)
    signo, logdet = np.linalg.slogdet(S + 1e-12 * np.eye(len(S)))
    tc = 0.5 * (np.sum(np.log(var)) - logdet)
    return 1 - np.exp(-tc / X.shape[0])


# ---------- K alternativa: complejidad neural (Tononi, Sporns y Edelman) ----------

def _tc_gauss(S):
    var = np.diag(S)
    _, logdet = np.linalg.slogdet(S)
    return 0.5 * (np.sum(np.log(var)) - logdet)


def complejidad_neural(X, max_subconjuntos=70, rng=None):
    """C_N = suma sobre k de [(k/n)·TC(X) - <TC(subconjuntos de tamaño k)>], gaussiana.
    En teoría es 0 si los canales son independientes. Se devuelve en nats, sin normalizar."""
    from itertools import combinations
    rng = rng or np.random.default_rng(0)
    S = np.cov(X) + 1e-9 * np.eye(X.shape[0])
    n = len(S)
    tc_total = _tc_gauss(S)
    cn = 0.0
    for k in range(1, n):
        subs = list(combinations(range(n), k))
        if len(subs) > max_subconjuntos:
            subs = [subs[i] for i in rng.choice(len(subs), max_subconjuntos, replace=False)]
        media = np.mean([_tc_gauss(S[np.ix_(s, s)]) for s in subs])
        cn += (k / n) * tc_total - media
    return max(cn, 0.0), tc_total


# ---------- F: tasa de diferenciación ----------

def lz76(bits):
    """Complejidad de Lempel-Ziv (1976), algoritmo de Kaspar y Schuster."""
    s = ''.join('1' if b else '0' for b in bits)
    n = len(s)
    i, k, l, c, k_max = 0, 1, 1, 1, 1
    while True:
        if s[i + k - 1] == s[l + k - 1]:
            k += 1
            if l + k > n:
                c += 1
                break
        else:
            k_max = max(k, k_max)
            i += 1
            if i == l:
                c += 1
                l += k_max
                if l + 1 > n:
                    break
                i, k, k_max = 0, 1, 1
            else:
                k = 1
    return c


def tasa_diferenciacion(X, fs):
    """Bits por segundo, promedio entre canales."""
    tasas = []
    for x in X:
        b = x > np.median(x)
        n = len(b)
        h = lz76(b) * np.log2(n) / n        # bits por muestra
        tasas.append(min(h, 1.0) * fs)
    return float(np.mean(tasas))


# ---------- rho: posición entre orden (0) y desorden (1) ----------

def wpe(x, d=4, tau=2):
    """Entropía de permutación ponderada (Fadlallah y colaboradores, 2013), normalizada.
    Cada patrón pesa según la varianza de su vector, así el ruido mínimo
    sobre mesetas no se lee como desorden."""
    n = len(x) - (d - 1) * tau
    idx = np.arange(d) * tau + np.arange(n)[:, None]
    V = x[idx]
    pesos = V.var(axis=1)
    if pesos.sum() == 0:
        return 0.0
    claves = (np.argsort(V, axis=1) * (d ** np.arange(d))).sum(axis=1)
    _, inv = np.unique(claves, return_inverse=True)
    p = np.bincount(inv, weights=pesos) / pesos.sum()
    p = p[p > 0]
    return float(-np.sum(p * np.log(p)) / log(factorial(d)))


def sincronia_global(X):
    """Fracción de varianza del primer componente principal, reescalada a [0, 1]:
    0 = canales independientes de igual varianza, 1 = un solo componente común."""
    C = np.corrcoef(X)
    lam = np.linalg.eigvalsh(C)
    n = len(lam)
    frac = lam[-1] / lam.sum()
    return float((frac - 1 / n) / (1 - 1 / n))


def rho(X, fs, d=4):
    tau = max(1, int(round(fs / 100)))      # fijado: un paso cada ~10 ms
    h = float(np.mean([wpe(x, d, tau) for x in X]))
    s = sincronia_global(X)
    return h * (1 - s), h, s


# ---------- Todo junto ----------

def medir(X, fs):
    """X: canales × muestras (una ventana). Devuelve un diccionario."""
    X = np.asarray(X, float)
    X = X - X.mean(axis=1, keepdims=True)
    H, C = zip(*(complejidad_estadistica(x) for x in X))
    H, C = float(np.mean(H)), float(np.mean(C))
    I = float(integracion(X))
    F = tasa_diferenciacion(X, fs)
    E = float(np.mean(X.var(axis=1)))
    cn_norm, tc = complejidad_neural(X)
    return {"H": H, "C": C, "I": I, "K": C * I, "F": F, "KxF": C * I * F,
            "CN": cn_norm, "TC": tc, "CNxF": cn_norm * F, "E": E}
