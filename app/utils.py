import pandas as pd

def carregar_materiais(caminho_csv: str) -> list[dict]:
    df = pd.read_csv(caminho_csv)
    df.fillna("", inplace=True)
    return df.to_dict(orient="records")

def buscar_material_por_id(materiais: list[dict], material_id: int):
    for m in materiais:
        if int(m.get("id", -1)) == material_id:
            return m
    return None