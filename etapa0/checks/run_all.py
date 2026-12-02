"""Roda todas as checagens da Etapa 0 e resume os resultados.

Uso:  python3 run_all.py
Cada script e independente e pode ser rodado sozinho:
  python3 check_lemma35.py
Saida 0 = passou; 1 = houve falha (ver o relatorio do script).
"""
import subprocess
import sys
import time

SCRIPTS = [
    ("Lema 3.5 (indice)", "check_lemma35.py"),
    ("Lema 5.5 (hi)", "check_lemma55.py"),
    ("Lema 5.6 (s=2)", "check_lemma56.py"),
    ("Lema 5.8 (cadeia segura)", "check_lemma58.py"),
    ("Lema 6.3 (tetos L_i)", "check_lemma63.py"),
    ("Lema 6.7 (teste inteiro)", "check_lemma67.py"),
    ("Lema 6.10 / Regra 6.11 / Lema 6.12", "check_cofactors.py"),
    ("Prop. 4.1 (teto de expoente)", "check_prop41.py"),
    ("Passo adversarial", "adversarial.py"),
    ("Testes diferenciais", "differential.py"),
]


def main():
    results = []
    for name, script in SCRIPTS:
        t0 = time.time()
        r = subprocess.run([sys.executable, script], capture_output=True, text=True)
        dt = time.time() - t0
        results.append((name, script, r.returncode, dt, r.stdout, r.stderr))
        status = "OK  " if r.returncode == 0 else "FALHOU"
        print(f"[{status}] {name} ({dt:.1f}s)")
        if r.returncode != 0:
            print(r.stdout[-3000:])
            if r.stderr:
                print("STDERR:", r.stderr[-2000:])
    print()
    print("== Resumo ==")
    for name, script, rc, dt, _, _ in results:
        print(f"  {'OK' if rc == 0 else 'FALHOU'}  {name}  ({dt:.1f}s)")
    n_fail = sum(1 for _, _, rc, _, _, _ in results if rc != 0)
    print(f"\n{n_fail} script(s) com falha em {len(results)}.")
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
