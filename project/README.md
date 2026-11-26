# Projeto final do CS50x

[Instruções oficiais](https://cs50.harvard.edu/x/2026/project/)

- [ ] Definir o problema, quem vai usar a solução e qual ação principal precisa funcionar.
- [ ] Escolher linguagem, bibliotecas e armazenamento depois de definir o fluxo principal.
- [ ] Construir uma primeira versão funcional e reproduzir o fluxo principal e pelo menos um caso de entrada inválida.
- [ ] Gravar uma demonstração de até três minutos e preencher o formulário do enunciado.
- [ ] Atualizar este README com o título, o link do vídeo, a descrição dos arquivos e as decisões de projeto.
- [ ] Enviar pelo procedimento oficial e abrir o [Gradebook](https://cs50.me/cs50x) para confirmar o reconhecimento da entrega.

O enunciado do projeto final permite IA como apoio, desde que a essência do trabalho seja sua e que seu uso seja citado nos comentários do código.

## Protótipo local — Estoque de Doações

O arquivo `rotaract-estoque.js` implementa um controle de doações por unidade para uma campanha do Rotaract. Escolhi esse tema para demonstrar persistência, validação de entrada e transações no SQLite. O programa registra entradas e saídas, calcula o saldo por item e exibe um histórico em ordem inversa. Os nomes são comparados sem distinção entre maiúsculas e minúsculas. Uma retirada acima do saldo falha e preserva o histórico.

Execute com Node.js 22.13 ou posterior a partir de `project`:

```powershell
node rotaract-estoque.js entrada "Arroz 1 kg" 12
node rotaract-estoque.js saida "Arroz 1 kg" 3
node rotaract-estoque.js estoque
node rotaract-estoque.js historico
```

O saldo esperado é 9. Os dados são guardados em `rotaract-estoque.db`. A variável `ROTARACT_ESTOQUE_DB` permite apontar para um banco temporário durante testes. O vídeo e o formulário do projeto final dependem da apresentação e da autoria do aluno.
