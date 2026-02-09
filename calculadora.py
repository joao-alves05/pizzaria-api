from cardapio import CARDAPIO, BEBIDAS


def calcular_pizza(sabores, tamanho):
    """
    Calcula o preço de uma pizza recebendo lista de sabores
    
    Parâmetros:
        sabores: list - lista com 0 a 3 sabores ["sabor1", "sabor2", "sabor3"]
        tamanho: str - tamanho da pizza (M, G, F)
    """
    
    # Validar tamanho
    if tamanho not in ["M", "G", "F"]:
        return {"erro": "Tamanho inválido! Use M, G ou F"}
    
    # Filtrar sabores válidos (remover None, "None", vazios)
    sabores_validos = []
    for sabor in sabores:
        if sabor is not None and str(sabor).strip() not in ["", "None"]:
            sabores_validos.append(sabor)
    
    # Verificar se há pelo menos 1 sabor
    if len(sabores_validos) == 0:
        return {"erro": "Selecione pelo menos 1 sabor!"}
    
    # Verificar limite de sabores por tamanho
    limites = {"M": 2, "G": 3, "F": 3}
    if len(sabores_validos) > limites[tamanho]:
        return {"erro": f"Pizza {tamanho} aceita no máximo {limites[tamanho]} sabores"}
    
    # Verificar se todos os sabores existem e coletar preços
    precos = []
    detalhes_sabores = []
    
    for sabor in sabores_validos:
        if sabor not in CARDAPIO:
            return {"erro": f"Sabor '{sabor}' não encontrado no cardápio!"}
        
        preco = CARDAPIO[sabor][tamanho]
        precos.append(preco)
        detalhes_sabores.append({"sabor": sabor, "preco": preco})
    
    # Preço final é o maior preço entre os sabores
    preco_final = max(precos)
    
    return {
        "tipo": "pizza",
        "valor": preco_final,
        "sabores": sabores_validos,
        "quantidade_sabores": len(sabores_validos),
        "tamanho": tamanho,
        "detalhes": detalhes_sabores,
        "mensagem": f"Pizza {tamanho} - {' + '.join(sabores_validos)} = R$ {preco_final:.2f}"
    }


def calcular_bebida(nome_bebida):
    """
    Calcula o preço de uma bebida
    """
    
    if not nome_bebida or str(nome_bebida).strip() in ["", "None"]:
        return {"erro": "Nome da bebida não informado!"}
    
    if nome_bebida not in BEBIDAS:
        return {"erro": f"Bebida '{nome_bebida}' não encontrada no cardápio!"}
    
    preco = BEBIDAS[nome_bebida]
    
    return {
        "tipo": "bebida",
        "valor": preco,
        "bebida": nome_bebida,
        "mensagem": f"{nome_bebida} = R$ {preco:.2f}"
    }


print(calcular_pizza(["Calabresa", "Mexicana"], "G"))