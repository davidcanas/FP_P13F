# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: P13F


## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

O programa requer Python 3 e o módulo rich (usado para tabelas e cores
no terminal). Para o instalar:

    pip install rich


## Executar o programa

Para executar o programa:

    python3 prog.py

Para usar outro ficheiro de voos, com o mesmo formato:

    python3 prog.py [ficheiro de voos]

Sem argumentos, o programa lê o ficheiro voos.txt. O ficheiro promocoes.txt
tem de estar na mesma pasta.


## Funcionalidades base

- Ler a base de dados de voos: implementada completa. Lê voos.txt ou o
  ficheiro indicado na linha de comando.
- Consultar voos (opção 1): implementada completa. Mostra todos os voos
  numa tabela e permite filtrar por origem, destino, data e preço máximo.
  Cada filtro pode ser ignorado com Enter.
- Adicionar voo à reserva (opção 2): implementada completa. Valida o
  código do voo e o número de lugares, que não pode exceder os disponíveis.
- Consultar a reserva (opção 3): implementada completa. Mostra origem,
  destino, data, lugares, preço, desconto e total a pagar.
- Descontos por destino: implementada completa. Lê promocoes.txt e aplica
  o desconto sempre que se calculam preços.
- Pagar e emitir fatura (opção 5): implementada completa. A fatura é uma
  tabela ordenada por data de partida, com subtotal, desconto e total.
  Depois de pagar, os lugares são atualizados e a reserva fica vazia.
- Terminar e guardar (opção 0): implementada completa. Grava os lugares
  disponíveis em voos.txt, no mesmo formato.


## Funcionalidades extra

- Remover reserva (opção 4): permite retirar da reserva um voo, pelo
  código, ou todos os voos com "all", antes de pagar.


## Casos de teste

Sugerimos usar uma cópia do voos.txt, porque o programa altera o ficheiro
quando se sai com a opção 0. Os resultados abaixo são para os ficheiros
originais.

1. Desconto: reservar 2 lugares no TP1820 (opção 2) e consultar a reserva
   (opção 3). O destino PDL tem 15% de desconto, por isso o total deve ser
   134.30 €.

2. Fatura por ordem de data: reservar 1 lugar no TP1354 e depois 1 lugar
   no TP1941, e pagar (opção 5). Mesmo tendo reservado o TP1354 primeiro,
   o TP1941 (dia 18) aparece antes na fatura.

3. Guardar os lugares: depois de pagar, sair com a opção 0 e abrir o
   voos.txt. Os voos pagos devem ter menos lugares.

4. Voo esgotado: tentar reservar o TP1017. O programa avisa que já não há
   lugares.

5. Código que não existe: tentar reservar o voo XX. O programa avisa que
   esse voo não existe.

6. Número de lugares inválido: no TP1354, tentar -1, abc e 9. Em todos os
   casos o programa recusa e explica porquê.

7. Lugares já reservados: reservar 2 lugares no TP1354 (que tem 6) e voltar
   a reservar o mesmo voo. O programa só deixa pedir os 4 que restam.

8. Filtros: na opção 1, aplicar origem LIS, destino PDL, data 2026-12-20 e
   preço máximo 80. Só aparece


