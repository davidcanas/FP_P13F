# GRUPO: P13F
# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

import sys
from datetime import datetime

# NOTA:O módulo rich é simples e intuitivo de usar, e permite-nos criar interfaces mais bonitas e interativas no terminal.
from rich import box  # https://rich.readthedocs.io/en/latest/console.html
from rich.console import Console
from rich.prompt import Prompt  # https://rich.readthedocs.io/en/latest/prompt.html
from rich.table import Table  # https://rich.readthedocs.io/en/latest/tables.html

console = Console()  # Importado do módulo Rich, irá substituir o print()


def ler_voos(ficheiro):
    """Lê os ficheiros de voos e retorna uma lista de dicionários com os voos."""

    voos = []
    cabecalho = ""
    try:
        with open(ficheiro, "r", encoding="utf-8") as f:
            # Vamos salvar o cabeçalho para podermos guardá-lo no ficheiro no final do programa
            cabecalho = f.readline()

            for linha in f:
                if linha.strip() == "":  # Ignora linhas em branco
                    continue
                try:
                    codigo, origem, destino, partida, preco, lugares = (
                        linha.strip().split(";")
                    )

                    voos.append(
                        {
                            "codigo": codigo,
                            "origem": origem,
                            "destino": destino,
                            "partida": partida,
                            "preco": float(preco),
                            "lugares": int(lugares),
                        }
                    )
                except ValueError:
                    console.print(
                        f"[yellow]Houve um erro ao ler a linha:\n {linha.strip()}[/yellow]"
                    )  # Uso de f-strings, que são equivalentes ao str.format() usado nas aulas
                    continue
    except FileNotFoundError:
        console.print(
            f"[bold red]Erro: O ficheiro '{ficheiro}' não foi encontrado.[/bold red]"
        )
    return voos, cabecalho


def ler_promocoes(ficheiro="promocoes.txt"):
    """Lê as promoções e retorna um dicionário com os destinos e descontos"""
    promocoes = {}
    try:
        with open(ficheiro, "r", encoding="utf-8") as f:
            next(
                f, None
            )  # Ignora o cabeçalho do ficheiro, para não ser lido como promoção
            for linha in f:
                if linha.strip() == "":
                    continue
                try:
                    destino, texto_desconto = linha.strip().split(";")
                    desconto = float(texto_desconto)
                    promocoes[destino.strip().upper()] = desconto
                except ValueError:
                    console.print(
                        f"[yellow]Houve um erro ao ler a linha:\n {linha.strip()}[/yellow]"
                    )
                    continue
    except FileNotFoundError:
        console.print(f"[yellow]Ficheiro '{ficheiro}' não encontrado. [/yellow]")
    return promocoes


def listar_voos(voos):
    tabela = Table(
        title="Voos disponíveis",
        title_style="bold cyan",
        box=box.ROUNDED,
        border_style="cyan",
        header_style="bold yellow",
    )
    tabela.add_column("Código", justify="center")
    tabela.add_column("Origem", justify="center")
    tabela.add_column("Destino", justify="center")
    tabela.add_column("Partida", justify="center")
    tabela.add_column("Preço", justify="center")
    tabela.add_column("Lugares", justify="center")

    for v in voos:
        tabela.add_row(
            str(v["codigo"]),
            str(v["origem"]),
            str(v["destino"]),
            str(v["partida"]),
            f"{v['preco']:.2f} €",
            str(v["lugares"]),
        )

    console.print(tabela)


def calcular_preco(voo, lugares, promocoes):
    """Cálcula o preço do voo, tendo em conta o nº de lugares e o desconto, caso exista."""
    subtotal = voo["preco"] * lugares
    desconto = promocoes.get(voo["destino"].upper(), 0)
    total = subtotal * (1 - desconto / 100)
    return subtotal, desconto, total


def procurar_voos(voos, origem=None, destino=None, data=None, preco_max=None):
    """Devolve os voos que cumprem os filtros preenchidos."""
    resultado = voos
    if origem:
        resultado = [v for v in resultado if v["origem"].lower() == origem.lower()]
    if destino:
        resultado = [v for v in resultado if v["destino"].lower() == destino.lower()]
    if data:
        resultado = [v for v in resultado if v["partida"].startswith(data)]
    if preco_max is not None:
        resultado = [v for v in resultado if v["preco"] <= preco_max]

    return resultado


def filtrar():
    """Pede os filtros (que são opcionais) ao utilizador."""
    console.print("[cyan]Prima [yellow]Enter[/yellow] para ignorar um filtro.[/cyan]")

    origem = Prompt.ask("Origem (ex: LIS)", show_default=False).strip()
    destino = Prompt.ask("Destino (ex: FNC)", show_default=False).strip()
    data = Prompt.ask("Data (formato: AAAA-MM-DD)", show_default=False).strip()
    texto_preco = Prompt.ask("Preço máximo", show_default=False).strip()

    preco_max = None
    if texto_preco:
        try:
            preco_max = float(texto_preco.replace(",", "."))
        except ValueError:
            console.print("[yellow]O preço é inválido, filtro ignorado.[/yellow]")

    return origem, destino, data, preco_max


def add_voo(voos, reserva):
    """Adiciona 'n' lugares de um voo à reserva"""
    codigo = (
        Prompt.ask("Código do voo").strip().upper()
    )  # Garante que 'tpxxx' e 'TPXXX' são considerados 'iguais'

    voo = None
    for v in voos:
        if v["codigo"].upper() == codigo:
            voo = v

    if voo is None:
        console.print("[red]Não existe nenhum voo com esse código.[/red]")
        return

    ja_reservados = reserva.get(voo["codigo"], 0)
    disponiveis = voo["lugares"] - ja_reservados

    if disponiveis <= 0:
        console.print("[yellow]Não há mais lugares neste voo.[/yellow]")
        return

    try:
        lugares = int(Prompt.ask(f"Número de lugares (disponíveis: {disponiveis})"))
    except ValueError:
        console.print("[red]Introduza um número inteiro válido.[/red]")
        return

    if lugares <= 0:
        console.print("[red]O número de lugares tem de ser superior a 0.[/red]")
    elif lugares > disponiveis:
        console.print(f"[red]Só pode pedir mais {disponiveis} lugares.[/red]")
    else:
        reserva[voo["codigo"]] = ja_reservados + lugares
        console.print("[green]Voo adicionado à reserva.[/green]")


def consultar_reserva(voos, reserva, promocoes):
    """Mostra os voos reservados (com os descontos e o total a pagar)"""
    if not reserva:
        console.print("[yellow]A reserva está vazia.[/yellow]")
        return

    tabela = Table(
        title="Lista de reservas",
        title_style="bold cyan",
        box=box.ROUNDED,
        border_style="cyan",
        header_style="bold yellow",
    )
    colunas = [
        "Código",
        "Origem",
        "Destino",
        "Partida",
        "Lugares",
        "Preço",
        "Desconto",
        "Total",
    ]
    for coluna in colunas:
        tabela.add_column(coluna, justify="center")

    total_reserva = 0
    for codigo, lugares in reserva.items():
        for v in voos:
            if v["codigo"] == codigo:
                subtotal, desconto, total = calcular_preco(v, lugares, promocoes)
                tabela.add_row(
                    codigo,
                    v["origem"],
                    v["destino"],
                    v["partida"],
                    str(lugares),
                    f"{v['preco']:.2f} €",
                    f"{desconto:.0f}%",
                    f"{total:.2f} €",
                )
                total_reserva += total

    console.print(tabela)
    console.print(f"[bold green]Total a pagar: {total_reserva:.2f} €[/bold green]")


def guardar_fatura(itens, promocoes, tsubtotal, tfinal, emissao):
    """Guarda a fatura num ficheiro de texto. Devolve o nome do ficheiro ou None se falhar."""
    fatura = f"fatura_{emissao.strftime('%Y%m%d_%H%M%S')}.txt"
    try:
        with open(fatura, "w", encoding="utf-8") as f:
            f.write(f"FATURA - Emitida em {emissao.strftime('%d/%m/%Y %H:%M:%S')}\n\n")
            f.write(
                f"{'Código':<8}{'Origem':<8}{'Destino':<8}{'Partida':<18}"
                f"{'Lug.':>5}{'Preço':>10}{'Subtotal':>11}{'Desc.':>7}{'Total':>11}\n"
            )
            for partida, codigo, lugares, voo in itens:
                subtotal, desconto, total = calcular_preco(voo, lugares, promocoes)
                f.write(
                    f"{codigo:<8}{voo['origem']:<8}{voo['destino']:<8}{partida:<18}"
                    f"{lugares:>5}{voo['preco']:>8.2f} €{subtotal:>9.2f} €"
                    f"{desconto:>6.0f}%{total:>9.2f} €\n"
                )
            f.write("\n")
            f.write(f"Subtotal: {tsubtotal:.2f} €\n")
            f.write(f"Desconto: {tsubtotal - tfinal:.2f} €\n")
            f.write(f"Total pago: {tfinal:.2f} €\n")
    except OSError:
        return None
    return fatura


def apagar_reserva(reserva, codigo):
    """Remove um voo da reserva (ou se 'all', remove todos os voos)"""
    if codigo == "ALL":
        reserva.clear()
        console.print("[green]Todas as reservas foram removidas.[/green]")
    elif codigo in reserva:
        del reserva[codigo]
        console.print(f"[green]Reserva do voo {codigo} removida.[/green]")
    else:
        console.print("[yellow]Não existe reserva com esse código.[/yellow]")


def pagar_reserva(voos, reserva, promocoes):
    """Mostra a fatura, confirma o pagamento e atualiza os lugares."""
    if not reserva:
        console.print("[yellow]A reserva está vazia.[/yellow]")
        return

    # Junta os voos reservados, com a data de partida em primeiro para ordenar
    itens = []
    for codigo, lugares in reserva.items():
        for v in voos:
            if v["codigo"] == codigo:
                itens.append((v["partida"], codigo, lugares, v))
    itens.sort()
    emissao = datetime.now()
    console.print(f"[cyan]Emitida em: {emissao.strftime('%d/%m/%Y %H:%M:%S')}[/cyan]")
    tabela = Table(
        title="Fatura",
        title_style="bold cyan",
        box=box.ROUNDED,
        border_style="cyan",
        header_style="bold yellow",
    )
    colunas = [
        "Código",
        "Origem",
        "Destino",
        "Partida",
        "Lugares",
        "Preço",
        "Subtotal",
        "Desconto",
        "Total",
    ]
    for coluna in colunas:
        tabela.add_column(coluna, justify="center")

    total_subtotal = 0
    total_final = 0
    for partida, codigo, lugares, voo in itens:
        subtotal, desconto, total = calcular_preco(voo, lugares, promocoes)
        tabela.add_row(
            codigo,
            voo["origem"],
            voo["destino"],
            partida,
            str(lugares),
            f"{voo['preco']:.2f} €",
            f"{subtotal:.2f} €",
            f"{desconto:.0f}%",
            f"{total:.2f} €",
        )
        total_subtotal += subtotal
        total_final += total

    console.print(tabela)
    console.print(f"Subtotal: {total_subtotal:.2f} €")
    console.print(f"Desconto: {total_subtotal - total_final:.2f} €")
    console.print(f"[bold green]Total a pagar: {total_final:.2f} €[/bold green]")

    resposta = Prompt.ask("Confirmar pagamento?", choices=["s", "n"])
    if resposta == "n":
        console.print("[yellow]Pagamento cancelado.[/yellow]")
        return

    for partida, codigo, lugares, voo in itens:
        voo["lugares"] -= lugares

    fatura = guardar_fatura(itens, promocoes, total_subtotal, total_final, emissao)
    reserva.clear()
    console.print("[green]Pagamento efetuado. Obrigado![/green]")
    if fatura:
        console.print(f"[green]A fatura foi guardada em '{fatura}'.[/green]")
    else:
        console.print(
            "[yellow]Houve um problema e não foi possível guardar a fatura.[/yellow]"
        )


def guardar_voos(ficheiro, voos, cabecalho=""):
    """Guarda os voos no ficheiro especificado."""
    try:
        with open(ficheiro, "w", encoding="utf-8") as f:
            f.write(cabecalho)
            for v in voos:
                linha = f"{v['codigo']};{v['origem']};{v['destino']};{v['partida']};{v['preco']:.2f};{v['lugares']}\n"
                f.write(linha)
    except OSError:  # Caso ocorra algum erro a salvar o ficheiro, retorna False, para no menu, ser mostrado o erro ao utilizador
        return False
    return True


def menu():
    # O módulo rich permite-nos criar tabelas  mais facilmente do que com print() e formatação manual
    tabela = Table(
        title="MENU",
        title_style="bold cyan",
        box=box.ROUNDED,
        border_style="cyan",
        show_header=False,
        padding=(0, 2),
    )
    tabela.add_column(justify="center", style="bold yellow")
    tabela.add_column()

    tabela.add_row("1", "Listar voos")
    tabela.add_row("2", "Reservar voo")
    tabela.add_row("3", "Consultar reserva")
    tabela.add_row("4", "Remover reserva")
    tabela.add_row("5", "Pagar e emitir fatura")
    tabela.add_section()
    tabela.add_row("0", "[red]Sair[/red]")

    console.print()
    console.print(tabela)

    while True:
        texto = Prompt.ask("[bold green]-> Escolhe uma opção[/bold green]")
        if texto in ["0", "1", "2", "3", "4", "5"]:
            return int(texto)
        console.print("[red]Opção inválida. Escolha um número de 0 a 5.[/red]")


def main():
    ficheiro = "voos.txt"  # Ficheiro de voos 'default' (padrão)

    # Caso seja especificado nos argumentos um ficheiro de voos diferente do 'default', então esse ficheiro será usado. (tal como pedido no enunciado do prof)
    if len(sys.argv) > 1:
        ficheiro = sys.argv[1]

    voos, cabecalho = ler_voos(ficheiro)
    promocoes = ler_promocoes()
    reserva = {}
    if not voos:
        console.print(
            "[yellow]Por favor verifique que o ficheiro existe e está no formato correto.[/yellow]"
        )
        return
    try:
        while True:
            opcao = menu()
            if opcao == 1:
                filtrar_bool = Prompt.ask(
                    "Deseja aplicar algum filtro nos voos?",
                    choices=["s", "n"],
                    default="n",
                )
                if filtrar_bool.lower() == "s":
                    origem, destino, data, preco_max = filtrar()
                else:
                    origem = destino = data = preco_max = None

                resultado = procurar_voos(voos, origem, destino, data, preco_max)
                if resultado:
                    listar_voos(resultado)
                else:
                    console.print(
                        "[yellow]Nenhum voo corresponde aos filtros.[/yellow]"
                    )
            elif opcao == 2:
                add_voo(voos, reserva)
            elif opcao == 3:
                consultar_reserva(voos, reserva, promocoes)
            elif opcao == 4:
                codigo = (
                    Prompt.ask("Código do voo a remover (ou all, para remover todos)")
                    .strip()
                    .upper()
                )
                apagar_reserva(reserva, codigo)
            elif opcao == 5:
                pagar_reserva(voos, reserva, promocoes)
            elif opcao == 0:
                if reserva:
                    console.print(
                        "[yellow]Tem reservas pendentes. Se sair agora, perderá essas reservas.[/yellow]"
                    )
                    resposta = Prompt.ask(
                        "Deseja mesmo sair? (s/n)", choices=["s", "n"], default="n"
                    )
                    if resposta.lower() != "s":
                        continue
                local = Prompt.ask(
                    "Qual é o nome do ficheiro onde deseja guardar os voos? (pressione Enter para usar o ficheiro atual)",
                    default=ficheiro,
                ).strip()
                if local == "":
                    local = ficheiro
                if not guardar_voos(local, voos, cabecalho):
                    console.print("[red]Erro ao guardar os voos.[/red]")
                else:
                    console.print(
                        f"[green]Voos guardados com sucesso no ficheiro '{local}'.[/green]"
                    )
                    break
    except KeyboardInterrupt:
        console.print("\n[red]Programa interrompido pelo utilizador.[/red]")


if __name__ == "__main__":
    main()
