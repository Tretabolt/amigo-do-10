#!/usr/bin/env python3
"""Roda toda a suite da Etapa 1. Uso: python3 run_all.py [nomes...]

Sem argumentos roda todos os test_*.py em ordem alfabetica.
Saida: uma linha por arquivo (OK/FALHA) + resumo. Codigo de saida
1 se qualquer arquivo falhar.
"""
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    nomes = sys.argv[1:] or sorted(p.name for p in HERE.glob("test_*.py"))
    falhas = []
    t0 = time.time()
    for nome in nomes:
        caminho = HERE / nome
        if not caminho.exists():
            print(f"{nome}: ARQUIVO NAO EXISTE")
            falhas.append(nome)
            continue
        t1 = time.time()
        r = subprocess.run([sys.executable, "-u", str(caminho)],
                           capture_output=True, text=True)
        dt = time.time() - t1
        ultima = [ln for ln in (r.stdout + r.stderr).splitlines()
                  if ln.strip()]
        status = "OK" if r.returncode == 0 else "FALHA"
        print(f"{nome}: {status} ({dt:.1f}s)"
              + (f" — {ultima[-1]}" if ultima else ""))
        if r.returncode != 0:
            falhas.append(nome)
            for ln in (r.stdout + r.stderr).splitlines():
                if "FALHA" in ln or "Error" in ln or "Traceback" in ln:
                    print("   ", ln)
    print(f"total: {len(nomes) - len(falhas)}/{len(nomes)} OK "
          f"({time.time() - t0:.1f}s)")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
