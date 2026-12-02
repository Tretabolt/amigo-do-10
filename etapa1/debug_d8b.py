"""Debug D8 (2): fecho_sigma e primos_num_alvo para o primo grande."""
from fractions import Fraction
from nucleo import No, Ipa, fatorar
from fecho import fecho_sigma
from prop41 import teto_expoente

amigo = [(5, 2), (7, 2), (11, 2), (1000003, 2), (1000033, 2), (1000037, 2)]
tau = Fraction(1, 1)
for p, a in amigo:
    tau *= Ipa(p, a)
print("num(tau) digitos:", len(str(tau.numerator)))
no0 = No([5, 7, 11, 1000003], 2, {5: 2, 7: 2, 11: 2},
         {5: 2, 7: 2, 11: 2, 1000003: 2}, 1000003, 1000100, None, tau)
print("primos_num_alvo:", sorted(no0.primos_num_alvo()))
print("333335666671 em primos_num_alvo?",
      333335666671 in no0.primos_num_alvo())
# fatora sigma(1000003^2) diretamente
s = 1000003**2 + 1000003 + 1
print("sigma(1000003^2) =", s, "fatores:", fatorar(s))
no = No([5, 7, 11, 1000003], 2, {5: 2, 7: 2, 11: 2},
        {5: 2, 7: 2, 11: 2, 1000003: 2}, 1000003, 1000100, None, tau)
conhecidos = set(no.C) | set(no.primos_num_alvo())
print("fecho_sigma(1000003,2):", fecho_sigma(1000003, 2, conhecidos))
print("teto_expoente(1000003, [2000067, L2]):",
      teto_expoente(no, 1000003, [2000067, 2000365027242059815598157961782228521669939931370]))
