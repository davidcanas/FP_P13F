# GRUPO: P13F

# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

import sys

def ler_voos():
    """Lê os ficheiros de voos em voos.txt e retorna um dicionário com os voos."""

    voos = []
    with open("voos.txt", "r") as f:
        next(f)  # Ignora a primeira linha (cabeçalho)
        for linha in f:
            codigo, origem, destino, partida, preco, lugares = linha.strip().split(";")
            voos.append({
                "codigo": codigo,
                "origem": origem,
                "destino": destino,
                "partida": partida,
                "preco": float(preco),
                "lugares": int(lugares),
            })
    return voos

def procurar_voos(voos, origem, destino):
    """Devolve todos os voos da rota indicada."""
    
    return [v for v in voos
            if v["origem"] == origem and v["destino"] == destino]


def menu():
    print("\n1. Listar voos")
    print("2. Reservar voo")
    print("3. Consultar reserva")
    print("0. Sair")
    num = int(input("Escolha uma opção: "))
    return num

def main():
    ...
      
if __name__ == "__main__":
    main()
