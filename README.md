# Planeta & Energia

Uma calculadora simples (HTML/CSS/JS) que estima a energia equivalente de uma massa usando a relação de Einstein **E = mc²** e converte o resultado para **J** e **kWh**. Também estima por quanto tempo essa energia sustentaria um consumo médio (ex.: consumo médio do Brasil em **GW**).

## Como executar

Este projeto é estático (roda no navegador), mas inclui um servidor local em Python para facilitar.

### Requisitos

- Python 3.x

### Rodando o servidor

No terminal, na pasta do projeto:

```bash
python app.py
```

Por padrão ele sobe em `http://127.0.0.1:8000/index.html` e tenta abrir o navegador automaticamente.

### Trocar a porta (opcional)

Você pode definir a variável `PORT`.

**PowerShell:**

```powershell
$env:PORT=8080
python app.py
```

## Como usar

1. Informe a **massa** e selecione a **unidade** (kg, g ou toneladas).
2. Ajuste o campo **Consumo médio (GW)** se quiser (valor padrão: 70 GW).
3. Clique em **Calcular**.

O painel de resultados mostra:

- Massa convertida para **kg**
- Energia em **J (joules)**
- Energia em **kWh**
- Consumo médio considerado (em GW)
- Tempo equivalente “alimentando o Brasil” (estimativa em s/min/horas/dias/anos)

## Como é calculado

- Conversão de massa para kg:
	- g → kg: divide por 1000
	- toneladas → kg: multiplica por 1000
- Energia:
	- **E = m · c²**, com **c = 299.792.458 m/s**
- Conversão para kWh:
	- **1 kWh = 3.600.000 J**
- Tempo equivalente para um consumo médio:
	- Potência: **P = (GW) · 10⁹ W**
	- Tempo: **t = E / P**

## Observação importante

Este é um cálculo **teórico** de conversão total de massa em energia. Não representa um processo prático do dia a dia.

## Estrutura

- `index.html` — interface e lógica (JavaScript embutido)
- `styles.css` — estilos
- `app.py` — servidor HTTP local simples
- `PNG/planetaterra.png` — imagem de fundo