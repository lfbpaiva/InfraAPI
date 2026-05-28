import requests
import csv

CEPS = [
    "85803260",
    "85801070",
    "85802010",
    "85803130",
    "85804455",
    "85806360",
    "85807240",
]

ARQUIVO_CSV = "dados.csv"


def buscar_cep(cep):
    url = f"https://viacep.com.br/ws/{cep}/json/"
    try:
        resposta = requests.get(url, timeout=5)
        if resposta.status_code == 200:
            dados = resposta.json()
            if "erro" not in dados:
                return dados
    except Exception as e:
        print(f"Erro ao buscar CEP {cep}: {e}")
    return None


def limpar_dado(dado):
    campos = ["cep", "logradouro", "bairro", "localidade", "uf"]
    resultado = {}
    for campo in campos:
        valor = dado.get(campo, "")
        resultado[campo] = valor if valor else "N/A"
    return resultado


def salvar_csv(registros):
    campos = ["cep", "logradouro", "bairro", "localidade", "uf"]
    with open(ARQUIVO_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(registros)
    print(f"\n{len(registros)} registros salvos em '{ARQUIVO_CSV}'")


if __name__ == "__main__":
    print("=== Iniciando coleta de CEPs ===\n")
    resultados = []

    for cep in CEPS:
        print(f"Buscando CEP {cep}...")
        dado = buscar_cep(cep)

        if dado:
            dado_limpo = limpar_dado(dado)
            resultados.append(dado_limpo)
            print(f"  OK -> {dado_limpo['logradouro']}, {dado_limpo['bairro']}")
        else:
            print(f"  ERRO -> CEP {cep} nao encontrado ou invalido")

    if resultados:
        salvar_csv(resultados)
    else:
        print("Nenhum dado coletado.")
