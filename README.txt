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

(Descreva aqui quaisquer funcionalidades ou aspetos extra que tenha
acrescentado no seu trabalho.)

...


## Casos de teste

(Coloque aqui sugestões de casos de teste, que entenda serem relevantes para
demonstrar a correção e robustez e funcionalidades do seu programa.)

...


