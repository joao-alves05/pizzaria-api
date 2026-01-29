# servidor.py
from flask import Flask, request, jsonify
from calculadora import CalculadoraPizza

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "servico": "API Calculadora de Pizzas - Pizzaria Ouro",
        "status": "online",
        "endpoints": [
            "/health",
            "/webhook/calcular-pizza",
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
        
        resultado = CalculadoraPizza.calcular_pizza_multisabor(sabores, tamanho)
        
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
        
        resultado = CalculadoraPizza.calcular_pedido_completo(itens)
        
        if "erro" in resultado:
            return jsonify({"erro": resultado["erro"]}), 400
        
        return jsonify(resultado)
    
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)