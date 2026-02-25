import json
from datetime import datetime


def limpar_string(valor):
    if isinstance(valor, str):
        return valor.replace("\xa0", " ").strip()
    return valor


def remover_nulos(dado):
    if isinstance(dado, dict):
        novo = {}
        for k, v in dado.items():
            if v is not None:
                novo[k] = remover_nulos(v)
        return novo

    if isinstance(dado, list):
        return [remover_nulos(item) for item in dado]

    return dado


def converter_data_realizacao(data_str):
    return datetime.strptime(data_str, "%d/%m/%Y %H:%M:%S")


def converter_data_arquivo(data_str):
    data = datetime.strptime(data_str, "%d/%m/%Y")
    return data.strftime("%Y-%m-%d 00:00:00")


def substituir_titulo(titulo, data_br, hora_br):
    if not isinstance(titulo, str):
        return titulo

    partes = titulo.split("...")
    if len(partes) >= 3:
        return f"{partes[0]}{data_br}{partes[1]}{hora_br}{'...'.join(partes[2:])}"
    else:
        return titulo.replace("...", f"{data_br} às {hora_br}")


def processar_item(item):
    item["nome"] = limpar_string(item.get("nome"))
    item["sobrenome"] = limpar_string(item.get("sobrenome"))

    data_str = item.get("dataRealizacao")
    if isinstance(data_str, str):
        data_obj = converter_data_realizacao(data_str)
        item["dataRealizacao"] = data_obj.strftime("%Y-%m-%d %H:%M:%S")

        data_br = data_obj.strftime("%d/%m/%Y")
        hora_br = data_obj.strftime("%H:%M:%S")
        item["titulo"] = substituir_titulo(item.get("titulo"), data_br, hora_br)

    if isinstance(item.get("descricao"), list):
        item["descricao"] = " ".join(item["descricao"])

    arquivos = item.get("arquivos", [])
    if isinstance(arquivos, list):
        for arq in arquivos:
            if isinstance(arq, dict) and isinstance(arq.get("data"), str):
                arq["data"] = converter_data_arquivo(arq["data"])

    item = remover_nulos(item)
    return item


def main():
    try:
        with open("entrada.json", "r", encoding="utf-8") as f:
            dados = json.load(f)

        if isinstance(dados, list):
            saida = [processar_item(item) for item in dados]
        else:
            saida = processar_item(dados)

        with open("saida.json", "w", encoding="utf-8") as f:
            json.dump(saida, f, indent=4, ensure_ascii=False)

        print("✅ OK! Gerado: saida.json")

    except Exception as e:
        print("❌ Erro:", e)


if __name__ == "__main__":
    main()