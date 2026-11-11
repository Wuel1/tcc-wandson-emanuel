"""Exporta apenas tabelas agregadas e figuras selecionadas pelo notebook."""

import hashlib
import json
import re
import unicodedata
from numbers import Integral, Real
from pathlib import Path

import pandas as pd


def _normalizar(valor):
    texto = re.sub(r"\s+", " ", str(valor)).strip().casefold()
    return "".join(c for c in unicodedata.normalize("NFKD", texto)
                   if not unicodedata.combining(c))


def validar_tabela(tabela, nomes_restritos=()):
    proibidas = {"nome", "email", "matricula", "id_participante", "id_registro",
                 "linha_excel", "linha_origem", "resposta_individual"}
    if proibidas.intersection(_normalizar(c) for c in tabela.columns):
        raise ValueError("Campo de identificação encontrado; exportação interrompida.")
    nomes = {_normalizar(n) for n in nomes_restritos if len(str(n)) >= 8}
    for coluna in tabela.select_dtypes(include=["object", "str", "string"]).columns:
        for valor in tabela[coluna].dropna():
            texto = str(valor)
            if re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", texto):
                raise ValueError("E-mail encontrado; exportação interrompida.")
            if re.search(r"\bP\d{3}\b", texto):
                raise ValueError("Código individual encontrado; exportação interrompida.")
            if any(nome in _normalizar(texto) for nome in nomes):
                raise ValueError("Possível nome de participante; exportação interrompida.")


def _escape(valor):
    mapa = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%",
            "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}",
            "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(mapa.get(c, c) for c in str(valor))


def _formatar(valor, coluna):
    if pd.isna(valor):
        return "NA"
    if isinstance(valor, Integral):
        return str(int(valor))
    if isinstance(valor, Real):
        casas = 6 if (coluna.startswith("p_") or "delta" in coluna
                      or "cenarios_14" in coluna or coluna == "principal_15_participantes") else 2
        return f"{float(valor):.{casas}f}".replace(".", ",")
    return _escape(valor)


ROTULOS = {
    "condicao": "Condição", "condicao_declarada": "Condição",
    "participantes": "n", "media": "Média", "mediana": "Mediana", "desvio_padrao": "DP",
    "minimo": "Mín.", "maximo": "Máx.", "q1": "Q1", "q3": "Q3", "medida": "Medida",
    "com_ia": "Com IA", "sem_ia": "Sem IA", "diferenca_com_menos_sem": "Diferença",
    "experimento": "Experimento", "n_com_ia": "n com IA", "n_sem_ia": "n sem IA",
    "u_com_ia": "U com IA", "p_bilateral": "p bilateral", "p_holm": "p Holm",
    "cliffs_delta": "Delta", "delta_ic95_inferior": "IC inf.", "delta_ic95_superior": "IC sup.",
    "questao_objetiva": "Q. obj.", "questao_gabarito": "Q. fonte", "conteudo": "Conteúdo",
    "dificuldade_estimada": "Dificuldade estimada", "questoes": "Itens",
    "acertos_com_ia": "Acertos com IA", "acertos_sem_ia": "Acertos sem IA",
    "percentual_com_ia": "Com IA (%)", "percentual_sem_ia": "Sem IA (%)",
    "diferenca_pp": "Dif. (p.p.)", "principal_15_participantes": "Principal (15)",
    "minimo_nos_cenarios_14": "Mín. (14)", "maximo_nos_cenarios_14": "Máx. (14)",
}


def _latex(tabela, colunas, titulo, etiqueta, nota):
    dados = tabela.loc[:, colunas]
    linhas = [r"\begin{table}[htbp]", r"\centering",
              r"\caption{" + _escape(titulo) + "}", r"\label{tab:" + etiqueta + "}",
              r"\resizebox{\linewidth}{!}{%",
              r"\begin{tabular}{" + "l" + "r" * (len(colunas) - 1) + "}",
              r"\toprule",
              " & ".join(_escape(ROTULOS.get(c, c.replace("_", " "))) for c in colunas) + r" \\",
              r"\midrule"]
    for valores in dados.itertuples(index=False, name=None):
        linhas.append(" & ".join(_formatar(v, c) for v, c in zip(valores, colunas)) + r" \\")
    linhas += [r"\bottomrule", r"\end{tabular}}", r"\par\smallskip",
               r"{\footnotesize Fonte: elaboração própria a partir dos dados da pesquisa.\par}",
               r"{\footnotesize Nota: " + _escape(nota) + r"\par}", r"\end{table}", ""]
    return "\n".join(linhas)


def exportar_tcc(tabelas, figuras, pasta, fontes, nomes_restritos, versoes):
    """Gera arquivos e verifica a leitura de volta dos CSVs e do Excel."""
    pasta = Path(pasta).resolve()
    fontes = [Path(p).resolve() for p in fontes]
    assert fontes and all(p.parent == fontes[0].parent for p in fontes)
    raiz_analises = fontes[0].parent.parent
    assert pasta.is_relative_to(raiz_analises) and not pasta.is_relative_to(fontes[0].parent)
    assert pasta == raiz_analises / "saidas" / "tcc"
    for chave, item in tabelas.items():
        assert re.fullmatch(r"(ordenacao|quicksort|geral)/[a-z_]+", chave)
        validar_tabela(item["dados"], nomes_restritos)
    hashes_fontes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in fontes}
    pasta.mkdir(parents=True, exist_ok=True)
    arquivos = []

    def registrar(arquivo, tipo, **dados):
        assert arquivo.resolve().is_relative_to(pasta)
        conteudo = arquivo.read_bytes()
        assert conteudo
        arquivos.append({"arquivo": arquivo.relative_to(pasta).as_posix(), "tipo": tipo,
                         "bytes": len(conteudo), "sha256": hashlib.sha256(conteudo).hexdigest(),
                         **dados})

    for chave, item in tabelas.items():
        grupo, nome = chave.split("/")
        destino = pasta / grupo / "tabelas"
        destino.mkdir(parents=True, exist_ok=True)
        tabela = item["dados"]
        csv = destino / (nome + ".csv")
        tabela.to_csv(csv, sep=";", decimal=",", encoding="utf-8-sig", index=False)
        registrar(csv, "csv", linhas=len(tabela), colunas=len(tabela.columns), titulo=item["titulo"])
        lida = pd.read_csv(csv, sep=";", decimal=",", encoding="utf-8-sig",
                           keep_default_na=False, na_values=[""], float_precision="round_trip")
        validar_tabela(lida, nomes_restritos)
        pd.testing.assert_frame_equal(lida, tabela.reset_index(drop=True), check_dtype=False,
                                      check_exact=False, rtol=1e-12, atol=1e-12)
        if item.get("colunas_tex"):
            tex = destino / (nome + ".tex")
            tex.write_text(_latex(tabela, item["colunas_tex"], item["titulo"],
                                   chave.replace("/", "-").replace("_", "-"),
                                   item["nota"]), encoding="utf-8")
            registrar(tex, "latex", titulo=item["titulo"])

    abas = {}
    excel = pasta / "resultados_agregados.xlsx"
    with pd.ExcelWriter(excel, engine="openpyxl") as writer:
        for chave, item in tabelas.items():
            grupo, nome = chave.split("/")
            aba = {"ordenacao": "ord", "quicksort": "quick", "geral": "geral"}[grupo] + "_" + nome
            assert len(aba) <= 31 and aba not in abas
            abas[aba] = chave
            item["dados"].to_excel(writer, sheet_name=aba, index=False)
            folha = writer.sheets[aba]
            folha.freeze_panes = "A2"
            folha.auto_filter.ref = folha.dimensions
            for coluna in folha.columns:
                largura = max(len(str(c.value or "")) for c in coluna)
                folha.column_dimensions[coluna[0].column_letter].width = min(48, max(12, largura + 2))
        writer.book.properties.creator = ""
        writer.book.properties.lastModifiedBy = ""
        writer.book.properties.title = "Resultados agregados dos experimentos de ordenação"
    with pd.ExcelFile(excel, engine="openpyxl") as leitor:
        assert set(leitor.sheet_names) == set(abas)
        for aba, chave in abas.items():
            lida = pd.read_excel(leitor, sheet_name=aba, keep_default_na=False, na_values=[""])
            validar_tabela(lida, nomes_restritos)
            pd.testing.assert_frame_equal(lida, tabelas[chave]["dados"].reset_index(drop=True),
                                          check_dtype=False, check_exact=False, rtol=1e-12, atol=1e-12)
    registrar(excel, "xlsx", abas=len(abas))

    for chave, item in figuras.items():
        assert re.fullmatch(r"(ordenacao|quicksort)/(distribuicao|dificuldades)", chave)
        grupo, nome = chave.split("/")
        destino = pasta / grupo / "graficos"
        destino.mkdir(parents=True, exist_ok=True)
        for extensao in ["png", "pdf"]:
            arquivo = destino / (nome + "." + extensao)
            metadados = {"Title": item["titulo"]}
            if extensao == "pdf":
                metadados.update({"Author": "", "CreationDate": None, "ModDate": None})
            item["figura"].savefig(arquivo, dpi=300, bbox_inches="tight", metadata=metadados)
            assinatura = b"%PDF-" if extensao == "pdf" else b"\x89PNG\r\n\x1a\n"
            assert arquivo.read_bytes().startswith(assinatura)
            registrar(arquivo, extensao, titulo=item["titulo"])

    versoes_path = pasta / "versoes.json"
    versoes_path.write_text(json.dumps(versoes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    registrar(versoes_path, "json")
    prefixo = pasta.relative_to(raiz_analises.parent).as_posix()
    inclusoes = ["% Gerado pela etapa 9. Caminhos relativos à raiz do repositório.",
                 "% Requer graphicx e booktabs, já presentes no Tcc.tex.", ""]
    for arquivo in arquivos:
        if arquivo["tipo"] == "latex":
            inclusoes.append(r"\input{" + prefixo + "/" + arquivo["arquivo"] + "}")
    for chave, item in figuras.items():
        inclusoes += [r"\begin{figure}[htbp]", r"\centering",
                      r"\includegraphics[width=\linewidth]{" + prefixo + "/" + chave.split("/")[0]
                      + "/graficos/" + chave.split("/")[1] + ".pdf}",
                      r"\caption{" + _escape(item["titulo"]) + "}",
                      r"\label{fig:" + chave.replace("/", "-") + "}",
                      r"{\footnotesize Fonte: elaboração própria a partir dos dados da pesquisa.\par}",
                      r"\end{figure}", ""]
    indice = pasta / "incluir_resultados.tex"
    indice.write_text("\n".join(inclusoes), encoding="utf-8")
    registrar(indice, "latex_indice")

    guia = """# Resultados agregados para o TCC

Gerados pela etapa 9 de analises/estudo.ipynb, que contém o código de reprodução
e as explicações metodológicas. O módulo analises/exportacao_tcc.py implementa
a escrita e a conferência dos arquivos. Os mapas de questões contêm enunciados
e metadados dos instrumentos, sem registros individuais dos participantes.

## Amostra e pontuação

São os mesmos 15 participantes vinculados pelo nome normalizado igual e único
nos dois experimentos, com alternância da condição declarada. Ordenação geral:
7 com IA e 8 sem IA; QuickSort: 8 com IA e 7 sem IA. Cada item vale 1 ponto,
com máximos de 24 e 20 pontos. A dificuldade é uma classificação pedagógica.

## Arquivos e formatos

- resultados_agregados.xlsx: uma aba por tabela, sem arredondamento de apresentação.
- ordenacao/ e quicksort/: tabelas e gráficos separados por experimento.
- geral/tabelas/: fluxo da amostra, resultados conjuntos e conferências.
- versoes.json: versões usadas nesta execução.
- manifesto.json: fontes, hashes, dimensões das tabelas e catálogo dos arquivos.
- incluir_resultados.tex: índice de tabelas e ambientes de figuras para LaTeX.

CSV: UTF-8 com BOM, separador ponto e vírgula, vírgula decimal, precisão preservada.
Excel: precisão numérica preservada dentro das limitações desse formato.
LaTeX: colunas compactas, duas casas em medidas descritivas e seis em valores-p
e Delta. Os mapas de enunciados completos ficam apenas em Excel e CSV.
PNG: 300 dpi. PDF: elementos vetoriais. Pontos destacados nos boxplots não foram excluídos.

## Uso no documento existente

O Tcc.tex da raiz já utiliza booktabs e graphicx. Exemplo para incluir uma tabela:

~~~latex
\\input{analises/saidas/tcc/ordenacao/tabelas/descritivas.tex}
~~~

Para um gráfico:

~~~latex
\\begin{figure}[htbp]
  \\centering
  \\includegraphics[width=\\linewidth]{analises/saidas/tcc/quicksort/graficos/distribuicao.pdf}
  \\caption{Distribuição das notas no experimento de QuickSort.}
  \\label{fig:quicksort-distribuicao}
\\end{figure}
~~~

Os caminhos consideram compilação a partir da raiz do repositório. No Overleaf,
preserve essa estrutura. O índice incluir_resultados.tex permite incluir todo
o conjunto, mas a escolha e a ordem no texto final dependem da redação.
A exportação não modifica Tcc.tex. Os arquivos LaTeX não foram compilados
automaticamente neste ambiente; seleção, paginação e apresentação final precisam
ser conferidas ao montar o documento.

## Leitura e limites

As diferenças são com IA menos sem IA. Percentuais por conteúdo ou dificuldade
usam participantes da condição multiplicados pelos itens do grupo. A diferença
de percentuais está em pontos percentuais. Não são percentuais de estudantes
que dominam um algoritmo. As taxas por questão e dificuldade são descritivas.

O valor-p principal é bilateral, por permutação exaustiva do U com empates;
Holm considera os dois testes. Os intervalos do Delta são individuais,
aproximados e calculados por bootstrap percentil, sem ajuste simultâneo.
Os extremos da retirada individual não são intervalos de confiança.
Não há classificação automática de significância por um nível pré-especificado.
Os resultados não demonstram aprendizagem duradoura, retenção ou causalidade.

As fontes originais em analises/resultados/ contêm dados pessoais e não integram
este pacote. Os hashes permitem conferir as versões usadas. Resumos de grupos
pequenos ainda precisam ser avaliados no contexto de divulgação.

## Reprodução

Use analises/.venv, instale analises/requirements.txt e execute o notebook em
ordem, com a pasta de execução em analises/. A etapa 9 atualiza os arquivos
gerados com os mesmos nomes, sem apagar ou corrigir as fontes.

## Catálogo de tabelas

| Tabela | Linhas | Colunas |
|---|---:|---:|
"""
    for chave, item in tabelas.items():
        grupo, nome = chave.split("/")
        guia += f"| [{chave}]({grupo}/tabelas/{nome}.csv) | {len(item['dados'])} | {len(item['dados'].columns)} |\n"
    leia_me = pasta / "LEIA-ME.md"
    leia_me.write_text(guia, encoding="utf-8")
    registrar(leia_me, "markdown")
    for item in arquivos:
        assert hashlib.sha256((pasta / item["arquivo"]).read_bytes()).hexdigest() == item["sha256"]
    assert hashes_fontes == {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in fontes}
    manifesto = {"origem": "analises/estudo.ipynb, etapa 9", "participantes_vinculados": 15,
                 "versoes": versoes, "fontes_sha256": hashes_fontes, "arquivos": arquivos,
                 "observacao": "Somente resultados agregados e metadados dos instrumentos. Não inclui o próprio hash."}
    (pasta / "manifesto.json").write_text(json.dumps(manifesto, ensure_ascii=False, indent=2) + "\n",
                                         encoding="utf-8")
    return pd.DataFrame(arquivos)
