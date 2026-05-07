def aplicar_cupom(codigo_cupom: str, valor_compra: float) -> float:
    codigo = codigo_cupom.lower()

    if codigo == "cupom10":
        return 0.10

    elif codigo == "cupom25":
        if valor_compra > 100:
            return 0.25
        return 0.0

    elif codigo == "descontovip":
        if valor_compra > 500:
            return 0.35
        return 0.0

    return 0.0