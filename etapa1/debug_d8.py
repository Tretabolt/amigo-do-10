"""Debug D8: por que o filho s=2 (q=1000003) nao encontra o amigo."""
from fractions import Fraction
from nucleo import No, Ipa
from cert import certifica, Estatisticas, _kill_hi, _kill_indice, _tetos_s2

amigo = [(5, 2), (7, 2), (11, 2), (1000003, 2), (1000033, 2), (1000037, 2)]
tau = Fraction(1, 1)
for p, a in amigo:
    tau *= Ipa(p, a)
print("tau =", float(tau), "exato:", tau)

# filho s=2 apos enumerar q=1000003 no no topo D8
filho = No([5, 7, 11, 1000003], 2, {5: 2, 7: 2, 11: 2},
           {5: 2, 7: 2, 11: 2, 1000003: 2},
           1000003, 1000100, None, tau)
print("filho:", filho)
print("p_sup:", float(filho.p_sup()), "R:", float(filho.R()),
      "delta:", float(filho.delta()))
est0 = Estatisticas()
try:
    print("kill_hi:", _kill_hi(filho, est0))
except Exception as e:
    print("kill_hi EXC:", type(e).__name__, e)
try:
    print("kill_indice:", _kill_indice(filho, est0))
except Exception as e:
    print("kill_indice EXC:", type(e).__name__, e)
try:
    print("tetos_s2:", _tetos_s2(filho))
except Exception as e:
    print("tetos_s2 EXC:", type(e).__name__, e)

est = Estatisticas()
certifica(filho, est)
print("nos:", est.nos, "amigos:", est.amigos, "recusas:", est.recusas)
