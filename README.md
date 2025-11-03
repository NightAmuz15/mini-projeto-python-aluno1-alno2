# mini-projeto-python-aluno1-alno2
Resolução e desenvolvimento dos projetos 1 e 2 da dupla Carlos Eduardo Rocha e Carlos Gabriel Raposo.

# Nota-2-trabalho-pytyhon
Resolução e desenvolvimento dos projetos 1 e 2 da dupla Carlos Eduardo Rocha e  Carlos Gabriel Raposo.
Mini Projeto Python – Programação I

Este repositório foi desenvolvido para a disciplina Programação I - Python, do curso de Bacharelado em Engenharia de Software. Ele contém os dois projetos correspondentes a segunda nota da disciplina, desenvolvidos pela dupla formada por Carlos Eduardo Rocha e Carlos Gabriel Raposo.

Projeto 1 – Sistema de Cadastro de Produtos (Mini Controle de Estoque)

O primeiro projeto consiste em um sistema simples de controle de estoque, voltado para uma loja de pequeno porte que deseja informatizar o gerenciamento de seus produtos. O sistema permite realizar operações básicas de cadastro, listagem, busca, atualização e exclusão de produtos, mantendo as informações organizadas em estruturas de dados do Python.

A estrutura de dados utilizada baseia-se em:
- Um dicionário para cada produto, contendo as chaves: código, nome, preço, quantidade e categoria.
- Uma lista principal que armazena todos os produtos cadastrados.
- Um conjunto (set) para controlar os códigos e evitar duplicações.
- Uma tupla que define as categorias disponíveis para seleção no momento do cadastro.

As funcionalidades disponíveis no menu principal são:
1. Cadastrar produto
2. Listar produtos
3. Buscar produto
4. Atualizar produto
5. Excluir produto
0. Sair

Para executar o sistema, basta abrir o terminal e digitar:
python projeto-aluno1.py



Projeto 2 – Sistema de Controle de Alunos e Notas

O segundo projeto tem como objetivo auxiliar professores no acompanhamento do desempenho de seus alunos. O sistema permite cadastrar alunos, registrar notas, calcular médias, exibir relatórios e identificar aprovados e reprovados com base nas notas informadas.

A estrutura de dados utilizada inclui:
- Um dicionário principal que armazena cada aluno, onde a chave é a matrícula e o valor é uma tupla com as notas.
- Um conjunto (set) para controlar nomes e evitar cadastros duplicados.
- Listas temporárias para o registro de notas antes da conversão em tuplas.

As funcionalidades disponíveis no menu principal são:
1. Cadastrar aluno
2. Registrar notas
3. Listar alunos e médias
4. Buscar aluno
5. Mostrar aprovados e reprovados
6. Relatórios
0. Sair

O sistema também permite gerar relatórios, que incluem:
- Alunos cadastrados
- Médias individuais
- Relação de aprovados (média maior ou igual a 7) e reprovados (média inferior a 7)

Para executar o sistema, utilizar o comando:
python projeto-aluno2.py



Integrantes da Dupla

Carlos Eduardo Rocha
Carlos Gabriel Raposo

Divisão das Responsabilidades

Projeto 1 – Sistema de Cadastro de Produtos: desenvolvido por Carlos Gabriel Raposo
Projeto 2 – Sistema de Controle de Alunos e Notas: desenvolvido por Carlos Eduardo Rocha 
