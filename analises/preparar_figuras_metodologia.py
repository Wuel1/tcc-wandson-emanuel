"""Prepara imagens agregadas já calculadas; não acessa planilhas pessoais.

Executar da raiz: analises/.venv/Scripts/python.exe analises/preparar_figuras_metodologia.py
"""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "analises" / "saidas" / "tcc"
DEST = ROOT / "imagens"


def main():
    for instrument in ("ordenacao", "quicksort"):
        for chart in ("distribuicao", "dificuldades"):
            shutil.copyfile(
                SOURCE / instrument / "graficos" / f"{chart}.png",
                DEST / f"notebook_{instrument}_{chart}.png",
            )

    # A tabela LaTeX é a fonte da captura, para preservar formatação e precisão.
    import subprocess
    import tempfile

    table = (SOURCE / "geral" / "tabelas" / "inferencia_consolidada.tex").read_text(
        encoding="utf-8"
    )
    document = (
        r"\documentclass{article}"
        r"\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}"
        r"\usepackage{lmodern,graphicx,booktabs}"
        r"\renewcommand{\tablename}{Tabela}"
        r"\usepackage[paperwidth=22cm,paperheight=4.5cm,margin=0.4cm]{geometry}"
        r"\pagestyle{empty}\begin{document}"
        + table
        + r"\end{document}"
    )
    with tempfile.TemporaryDirectory(prefix="tcc_figura_") as temporary:
        folder = Path(temporary)
        (folder / "tabela.tex").write_text(document, encoding="utf-8")
        result = subprocess.run(
            ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "tabela.tex"],
            cwd=folder, capture_output=True, text=True,
        )
        if result.returncode:
            raise RuntimeError(result.stdout[-3000:])
        subprocess.run(
            ["pdftoppm", "-singlefile", "-r", "300", "-png",
             str(folder / "tabela.pdf"), str(DEST / "notebook_inferencia")],
            check=True, capture_output=True,
        )
    print("Quatro gráficos copiados e tabela inferencial renderizada em imagens/.")


if __name__ == "__main__":
    main()
