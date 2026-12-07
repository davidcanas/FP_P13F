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

    python3 prog.py [ficheiro]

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
- Terminar e guardar (opção 0): implementada completa. Ao sair, o
  programa pergunta onde guardar os lugares disponíveis. Com Enter grava
  no ficheiro que foi lido, ou pode indicar outro nome. Mantém o mesmo
  formato, cabeçalho incluído.
- Interface e robustez: implementada completa. O programa tem um menu
  numerado e trata inputs inválidos (códigos que não existem, lugares a
  mais ou que não são números). Se o ficheiro de voos não existir, avisa e
  termina; se tiver linhas mal formadas, avisa e ignora-as. Se o
  promocoes.txt faltar ou tiver linhas inválidas, avisa e o programa
  continua (as linhas inválidas são ignoradas).


## Funcionalidades extra

1. Interface com o módulo rich (tabelas e cores).
2. Filtros combináveis na listagem: origem, destino, data e preço máximo.
   Pode usar um, vários ou nenhum (Enter ignora o filtro). A origem e o
   destino não distinguem maiúsculas de minúsculas. O formato de data
   aceite é AAAA-MM-DD, e também prefixos (por exemplo, 2026-12 para o
   mês todo).
3. Remover voos da reserva: opção 4, por código ou "all" para remover
   todos.
4. Aviso ao sair com reservas por pagar: se o utilizador confirmar a
   saída, a reserva perde-se, mas os lugares dos voos já pagos são
   gravados.
5. Data e hora de emissão na fatura.
6. Fatura guardada num ficheiro de texto, fatura_AAAAMMDD_HHMMSS.txt, na
   pasta onde o programa é executado, com a data e hora de emissão, os
   voos, o subtotal, o desconto e o total.
7. Ao usar Ctrl+C o programa termina com uma mensagem, sem erros
   no ecrã. Nesse caso os lugares não são gravados, porque só se gravam
   ao sair pela opção 0.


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

3. Cancelar o pagamento: responder "n" à confirmação. A reserva mantém-se,
   os lugares não mudam e não é criado nenhum ficheiro de fatura.

4. Fatura em ficheiro: depois de pagar, existe um ficheiro
   fatura_AAAAMMDD_HHMMSS.txt com a data e hora de emissão, a tabela, o
   desconto e o total, iguais aos mostrados no ecrã.

5. Guardar os lugares: depois de pagar, sair com a opção 0 e abrir o
   voos.txt. Os voos pagos devem ter menos lugares e o cabeçalho continua
   na primeira linha. Gravar para outro nome e voltar a abrir com o
   programa dá o mesmo resultado.

6. Sair com reserva por pagar: responder "n" volta ao menu; responder "s"
   grava os lugares e termina.

7. Voo esgotado: tentar reservar o TP1017. O programa avisa que já não há
   lugares.

8. Código inexistente: tentar reservar o voo XX. O programa avisa que esse
   voo não existe.

9. Número de lugares inválido: no TP1354, tentar -1, 0, abc e 9. Em todos
   os casos o programa recusa e explica porquê.

10. Lugares já reservados: reservar 2 lugares no TP1354 (que tem 6) e
    voltar a reservar o mesmo voo. O programa só deixa pedir os 4 que
    restam.

11. Filtros: na opção 1, origem LIS, destino PDL, data 2026-12-20 e preço
    máximo 80: só aparece o TP1820. Mantendo os restantes filtros, mas com
    destino FNC, não aparece nenhum voo e o programa avisa. Enter em todos
    os filtros lista tudo.

12. Remover reserva: usar a opção 4 com o código de um voo, ou com "all".
    Ao consultar a reserva, os voos removidos já não aparecem. Uma reserva
    vazia é avisada nas opções 3 e 5.

13. Erros nos ficheiros: "python3 prog.py nada.txt" avisa que o ficheiro
    não existe. Com uma linha mal formada (por exemplo, "lixo" no fim ou
    "abc" no preço), o programa avisa e ignora essa linha.

14. Gravar para um caminho inválido (ex.: /abcsdkskds/a.txt): o programa
    mostra o erro e volta ao menu, sem perder os dados.

15. Usar Ctrl+C no menu: o programa mostra uma mensagem e termina sem erros
    e sem alterar o ficheiro de voos.