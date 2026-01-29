# calculadora.py
from cardapio import CARDAPIO, BEBIDAS
from typing import List, Dict

class CalculadoraPizza:
    
    @staticmethod
    def calcular_pizza_multisabor(sabores: List[str], tamanho: str) -> Dict:
        if tamanho not in ["M", "G", "F"]:
            return {"erro": "Tamanho inválido. Use M, G ou F"}
        
        limites = {"M": 2, "G": 3, "F": 3}
        if len(sabores) > limites[tamanho]:
            return {"erro": f"Pizza {tamanho} aceita no máximo {limites[tamanho]} sabores"}
        
        precos = []
        detalhes = []
        
        for sabor in sabores:
            if sabor not in CARDAPIO:
                return {"erro": f"Sabor '{sabor}' não encontrado no cardápio"}
            
            preco = CARDAPIO[sabor][tamanho]
            precos.append(preco)
            detalhes.append({"sabor": sabor, "preco": preco})
        
        maior_preco = max(precos)
        
        return {
            "valor": maior_preco,
            "sabores": sabores,
            "tamanho": tamanho,
            "detalhes": detalhes,
            "mensagem_formatada": f"🍕 Pizza {tamanho} - {' • '.join(sabores)}\nValor: *R$ {maior_preco:.2f}*"
        }
    
    @staticmethod
    def calcular_pedido_completo(itens: List[Dict]) -> Dict:
        total = 0
        itens_calculados = []
        
        for item in itens:
            if item["tipo"] == "pizza":
                resultado = CalculadoraPizza.calcular_pizza_multisabor(
                    item["sabores"], 
                    item["tamanho"]
                )
                if "erro" in resultado:
                    return resultado
                
                total += resultado["valor"]
                itens_calculados.append({
                    "tipo": "pizza",
                    "descricao": f"Pizza {resultado['tamanho']} - {' • '.join(resultado['sabores'])}",
                    "valor": resultado["valor"]
                })
            
            elif item["tipo"] == "bebida":
                nome = item["nome"]
                if nome not in BEBIDAS:
                    return {"erro": f"Bebida '{nome}' não encontrada"}
                
                valor = BEBIDAS[nome]
                total += valor
                itens_calculados.append({
                    "tipo": "bebida",
                    "descricao": nome,
                    "valor": valor
                })
        
        return {
            "valor_total": total,
            "itens": itens_calculados,
            "quantidade_itens": len(itens_calculados)
        }