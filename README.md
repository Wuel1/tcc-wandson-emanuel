# ChatGPT e aprendizagem de algoritmos de ordenação

Trabalho de Conclusão de Curso de **Wandson Emanuel dos Santos Silva**, em Engenharia da Computação na Universidade Federal Rural de Pernambuco — Unidade Acadêmica de Belo Jardim (UFRPE/UABJ).

**Título:** Avaliação do impacto do ChatGPT na aprendizagem de tópicos de algoritmos e estrutura de dados: algoritmos de ordenação.

O estudo examina o desempenho de estudantes em avaliações de algoritmos de ordenação realizadas nas condições com e sem apoio do ChatGPT. Os resultados devem ser interpretados junto das condições de aplicação e das limitações descritas no trabalho.

## Para consultar o trabalho

- **[Ler o TCC em PDF](Tcc.pdf)**
- [Consultar o guia das análises](analises/README.md)
- [Baixar as tabelas de resultados agregados](analises/saidas/tcc/resultados_agregados.xlsx)

## Organização

| Arquivo ou pasta | Conteúdo |
|---|---|
| [Tcc.tex](Tcc.tex) | Fonte principal do documento em LaTeX. |
| [Tcc_overleaf.tex](Tcc_overleaf.tex) e [Tcc_overleaf.pdf](Tcc_overleaf.pdf) | Cópias para uso no Overleaf. |
| [referencias.bib](referencias.bib) | Referências bibliográficas. |
| [imagens/](imagens/) | Figuras utilizadas no TCC. |
| [analises/](analises/) | Notebook, código de exportação e resultados agregados. |

## Compilar o documento

Em uma instalação LaTeX com **pdfLaTeX, abnTeX2 e BibTeX**, execute na raiz:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error Tcc.tex
```

No Overleaf, envie `Tcc.tex`, `referencias.bib` e a pasta `imagens/`, escolha `Tcc.tex` como documento principal e use o compilador **pdfLaTeX**.

## Dados e reprodução

O código e os resultados agregados estão disponíveis para consulta. As planilhas originais contêm cadastros dos participantes e não integram a versão pública do repositório. A execução completa do notebook depende do acesso autorizado a esses arquivos, conforme as instruções do [guia das análises](analises/README.md#como-reproduzir-o-notebook).

Arquivos temporários de compilação, cópias de trabalho e PDFs de fontes consultadas ficam apenas no ambiente local.
