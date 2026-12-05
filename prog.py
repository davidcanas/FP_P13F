# GRUPO: P13F
# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

import sys

# NOTA:O módulo rich permite-nos criar interfaces mais bonitas e interativas no terminal. Para instalar este módulo, podem usar o comando:
from rich import box
from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table

console = Console()  # Para ser usado em todo o programa, vem do módulo Rich.


def ler_voos(ficheiro):
    """Lê os ficheiros de voos e retorna uma lista de dicionários com os voos."""

    voos = []
    try:
        with open(ficheiro, "r", encoding="utf-8") as f:
            next(
                f, None
            )  # Ignora a primeira linha (cabeçalho), o None evita uma exception caso o ficheiro esteja vazio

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
    return voos


def ler_promocoes(ficheiro="promocoes.txt"):
    """Lê as promoções e retorna um dicionário com os destinos e descontos"""
    promocoes = {}
    try:
        with open(ficheiro, "r", encoding="utf-8") as f:
            next(f, None)  # Tal como na função ler_voos, ignora o cabeçalho
            for linha in f:
                if linha.strip() == "":
                    continue
                destino, texto_desconto = linha.strip().split(";")
                desconto = float(texto_desconto)
                promocoes[destino.strip().upper()] = desconto
    except FileNotFoundError:
        console.print(
            f"[yellow]Ficheiro '{ficheiro}' não encontrado. Sem descontos.[/yellow]"
        )
    return promocoes


def listar_voos(voos):

    tabela = Table(
        title="Voos Disponíveis",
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
            str(v["preco"]),
            str(v["lugares"]),
        )

    console.print(tabela)


def calcular_preco(voo, lugares, promocoes):
    """Retorna o subtotal, o desconto e o total do voo."""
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


def pedir_filtros():
    """Pede os filtros (opcionais) ao utilizador."""
    console.print("[cyan]Prima [yellow]Enter[/yellow] para ignorar um filtro.[/cyan]")

    origem = Prompt.ask("Origem", show_default=False).strip()
    destino = Prompt.ask("Destino", show_default=False).strip()
    data = Prompt.ask("Data", show_default=False).strip()
    texto_preco = Prompt.ask("Preço máximo", show_default=False).strip()

    preco_max = None
    if texto_preco:
        try:
            preco_max = float(texto_preco.replace(",", "."))
        except ValueError:
            console.print("[yellow]Preço inválido, filtro ignorado.[/yellow]")

    return origem, destino, data, preco_max


def menu():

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
    if len(sys.argv) > 1:
        ficheiro = sys.argv[1]

    voos = ler_voos(ficheiro)
    promocoes = ler_promocoes()
    if not voos:
        console.print(
            "[yellow]Por favor, verifique se o ficheiro existe e está no formato correto.[/yellow]"
        )
        return
    while True:
        opcao = menu()
        if opcao == 1:
            origem, destino, data, preco_max = pedir_filtros()
            resultado = procurar_voos(voos, origem, destino, data, preco_max)
            if resultado:
                listar_voos(resultado)
            else:
                console.print("[yellow]Nenhum voo corresponde aos filtros.[/yellow]")
        elif opcao == 2:
            console.print("...")
        elif opcao == 3:
            console.print(".....")
        elif opcao == 4:
            console.print(".......")
        elif opcao == 5:
            console.print("......")
        elif opcao == 0:
            console.print()
            break
        else:
            console.print(
                "[bold red]Selecionou uma opção inválida, por favor escolha uma opção válida. [/bold red]"
            )


if __name__ == "__main__":
    main()
