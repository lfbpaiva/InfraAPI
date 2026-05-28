import csv
from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="API de Endereços",
    description="Retorna endereços coletados da ViaCEP e salvos localmente.",
    version="1.0",
)

ARQUIVO_CSV = "dados.csv"


def ler_csv():
    enderecos = []
    try:
        with open(ARQUIVO_CSV, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for linha in reader:
                enderecos.append(dict(linha))
    except FileNotFoundError:
        pass
    return enderecos


@app.get("/enderecos")
def listar_enderecos():
    enderecos = ler_csv()
    if not enderecos:
        raise HTTPException(
            status_code=404,
            detail="Nenhum dado encontrado. Execute 'python coletar.py' primeiro.",
        )
    return enderecos


@app.get("/enderecos/{cep}")
def buscar_por_cep(cep: str):
    enderecos = ler_csv()
    cep_limpo = cep.replace("-", "")
    for endereco in enderecos:
        if endereco["cep"].replace("-", "") == cep_limpo:
            return endereco
    raise HTTPException(status_code=404, detail=f"CEP {cep} nao encontrado.")
