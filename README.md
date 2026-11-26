# CS50x 2026 — Resoluções para comparar

Resoluções de referência organizadas pelos enunciados oficiais do CS50x 2026. Inclui as atividades obrigatórias das semanas 0 a 9, com uma opção em cada grupo de alternativas, e um exemplo de projeto final. Use a pasta do exercício como raiz ao comparar a estrutura de arquivos.

| Semana | Pastas |
| --- | --- |
| [0](https://cs50.harvard.edu/x/2026/psets/0/) | `scratch` |
| [1](https://cs50.harvard.edu/x/2026/psets/1/) | `me`, `mario-more`, `cash` |
| [2](https://cs50.harvard.edu/x/2026/psets/2/) | `scrabble`, `readability`, `caesar` |
| [3](https://cs50.harvard.edu/x/2026/psets/3/) | `sort`, `plurality`, `runoff` |
| [4](https://cs50.harvard.edu/x/2026/psets/4/) | `volume`, `filter-less`, `recover` |
| [5](https://cs50.harvard.edu/x/2026/psets/5/) | `inheritance`, `speller` |
| [6](https://cs50.harvard.edu/x/2026/psets/6/) | `sentimental-hello`, `sentimental-mario-less`, `sentimental-cash`, `sentimental-readability`, `dna` |
| [7](https://cs50.harvard.edu/x/2026/psets/7/) | `songs`, `movies`, `fiftyville` |
| [8](https://cs50.harvard.edu/x/2026/psets/8/) | `trivia`, `homepage` |
| [9](https://cs50.harvard.edu/x/2026/psets/9/) | `birthdays`, `finance` |
| [Projeto final](https://cs50.harvard.edu/x/2026/project/) | `project` com o protótipo Estoque de Doações |

`scratch/Harvard.sb3` é o projeto Scratch já existente. A opção Mario em C é *More*, pois o código local imprime duas pirâmides. O Mario em Python é *Less*. A atividade introdutória Hello, World fica fora da lista de envios do Problem Set 1.

## Arquivos de distribuição para testes

- Filter Less usa o `helpers.c` desta pasta em conjunto com os demais arquivos do [ZIP oficial](https://cdn.cs50.net/2026/x/psets/4/filter-less.zip).
- Speller usa o `dictionary.c` desta pasta em conjunto com o programa, os cabeçalhos, o Makefile e os dicionários do [ZIP oficial](https://cdn.cs50.net/2026/x/psets/5/speller.zip).
- Sort, Recover, DNA, Songs e Movies usam executáveis ou dados dos respectivos enunciados. Fiftyville já tem o banco original na pasta principal `week7/fiftyville` do projeto.
- Finance aceita o módulo `helpers.py` do [ZIP oficial](https://cdn.cs50.net/2026/x/psets/9/finance.zip) para consultar as cotações do curso. Sem ele, o app usa três cotações fixas para comparação local.

## Verificação

Fiftyville foi executado na base oficial e as seis consultas rodaram com sucesso. Songs e Movies foram verificados em bases sintéticas. Em 25/11/2026, com os ZIPs oficiais: plurality, runoff, volume e inheritance foram refeitos sobre o código de distribuição (só os TODOs preenchidos) e testados; speller bateu com as 28 chaves oficiais; os 4 filtros do filter-less conferem pixel a pixel; o hash do Bootstrap da homepage confere; finance recebeu o `helpers.py` oficial e passou nos testes equivalentes ao check50. Pendentes: medir o `sort` com `time` e rodar `check50`/`valgrind` na distro harvard.

A semana 10 encerra o conteúdo e remete ao projeto final. A pasta `project` traz um exemplo de escopo próprio. O projeto final inclui uma demonstração gravada e a documentação correspondente, conforme o [enunciado](https://cs50.harvard.edu/x/2026/project/).
