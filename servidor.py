# servidor.py
from flask import Flask, request, jsonify
from calculadora import calcular_pizza, calcular_bebida

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "servico": "API Calculadora de Pizzas - Pizzaria Ouro",
        "status": "online",
        "endpoints": [
            "/health",
            "/webhook/calcular-pizza",
            "/webhook/calcular-bebida",
            "/webhook/calcular-pedido"
        ]
    })

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "servico": "Calculadora de Pizzas"})

@app.route('/webhook/calcular-pizza', methods=['POST'])
def calcular_pizza_endpoint():
    try:
        dados = request.json
        sabores = dados.get("sabores", [])
        tamanho = dados.get("tamanho", "G")
        
        resultado = calcular_pizza(sabores, tamanho)
        
        if "erro" in resultado:
            return jsonify({"erro": resultado["erro"], "valor": 0}), 400
        
        return jsonify(resultado)
    
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route('/webhook/calcular-bebida', methods=['POST'])
def calcular_bebida_endpoint():
    try:
        dados = request.json
        nome_bebida = dados.get("bebida", "")
        
        resultado = calcular_bebida(nome_bebida)
        
        if "erro" in resultado:
            return jsonify({"erro": resultado["erro"], "valor": 0}), 400
        
        return jsonify(resultado)
    
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route('/webhook/calcular-pedido', methods=['POST'])
def calcular_pedido_endpoint():
    try:
        dados = request.json
        itens = dados.get("itens", [])
        
        total = 0
        itens_calculados = []
        
        for item in itens:
            if item.get("tipo") == "pizza":
                resultado = calcular_pizza(item.get("sabores", []), item.get("tamanho", "G"))
                if "erro" in resultado:
                    return jsonify({"erro": resultado["erro"]}), 400
                
                total += resultado["valor"]
                itens_calculados.append(resultado)
            
            elif item.get("tipo") == "bebida":
                resultado = calcular_bebida(item.get("bebida", ""))
                if "erro" in resultado:
                    return jsonify({"erro": resultado["erro"]}), 400
                
                total += resultado["valor"]
                itens_calculados.append(resultado)
        
        return jsonify({
            "valor_total": total,
            "itens": itens_calculados,
            "quantidade_itens": len(itens_calculados)
        })
    
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)