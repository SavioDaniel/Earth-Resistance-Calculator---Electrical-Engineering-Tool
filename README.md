# ⚡ Calculadora de Resistência de Aterramento

Programa em Python que estima a resistência de um aterramento elétrico a partir da resistividade do solo e das medidas do eletrodo.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-interface-2C3E50?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-gráficos-11557C?style=for-the-badge)

## O que ele faz

- Calcula a resistência de quatro configurações de aterramento
- Classifica o resultado por faixas, de até 1 Ω a mais de 10 Ω
- Sugere melhorias quando a resistência passa de 10 Ω
- Mostra em gráficos o efeito do solo, do comprimento e do diâmetro da haste

## Programas

Os arquivos ficam na pasta `aterramento/`:

| Arquivo | O que é | Precisa instalar |
|---|---|---|
| `Calculo_Geral_Aterramento.py` | Calculadora com interface gráfica (**comece por aqui**) | Nada além do Python |
| `Calculo_Simples.py` | Versão para o terminal, com o cálculo detalhado para hastes | Nada além do Python |
| `Interface_Grafica.py` | Demonstração interativa com gráficos para uma haste | `matplotlib` e `numpy` |

## Como rodar

Você precisa do Python 3. No Linux, talvez seja preciso instalar o Tkinter à parte (`sudo apt install python3-tk`).

```bash
git clone https://github.com/SavioDaniel/Earth-Resistance-Calculator---Electrical-Engineering-Tool.git
cd Earth-Resistance-Calculator---Electrical-Engineering-Tool/aterramento
python Calculo_Geral_Aterramento.py
```

Depois, escolha o tipo de eletrodo, informe a resistividade do solo, preencha as medidas e clique em **Calcular resistência**. Use ponto nos decimais, como `0.016`.

Para abrir a demonstração com gráficos:

```bash
pip install matplotlib numpy
python Interface_Grafica.py
```

## Fórmulas da calculadora principal

| Configuração | Fórmula |
|---|---|
| Haste vertical única | `R = ρ/(2πL) × [ln(4L/d) − 1]` |
| Múltiplas hastes em linha | `R = ρ/(2πnL) × [ln(4L/d) − 1 + 2(L/s) × ln(2n/π)]` |
| Condutor horizontal enterrado | `R = ρ/(2πL) × [ln(2L/d) + ln(L/2h) − 2 + 2h/L]` |
| Malha | `R = ρ × (1/L + 1/√(20A)) × [1 + 1/(1 + h√(A/10))]` |

`ρ`: resistividade do solo (Ω·m) · `L`: comprimento do eletrodo ou total de condutores da malha (m) · `d`: diâmetro (m) · `n`: número de hastes · `s`: espaçamento entre hastes (m) · `h`: profundidade (m) · `A`: área da malha (m²)

## Exemplos

Resultados da calculadora principal para um solo de 100 Ω·m:

| Configuração | Medidas | Resultado |
|---|---|---|
| Haste única | L = 3 m, d = 0,016 m | 29,82 Ω |
| 3 hastes em linha | L = 2,4 m, d = 0,016 m, s = 2,4 m | 14,79 Ω |
| Condutor horizontal | L = 15 m, d = 0,010 m, h = 0,6 m | 9,14 Ω |
| Malha | A = 36 m², L = 24 m, h = 0,5 m | 11,94 Ω |

## Limitações

- As fórmulas são simplificadas e consideram o solo uniforme.
- As versões gráfica e de terminal usam métodos diferentes para múltiplas hastes e condutor horizontal, por isso os resultados não coincidem nesses casos. A demonstração com gráficos também usa uma fórmula mais simples para a haste.
- As faixas de classificação são uma referência geral e não substituem a consulta às normas.

> ⚠️ Projeto de estudo. Não use os resultados como base única para uma instalação real: o projeto deve ser feito por profissional habilitado e confirmado por medição no local.

## Autor

**Sávio Daniel**, formado em Engenharia da Computação.

[GitHub](https://github.com/SavioDaniel) · [LinkedIn](https://www.linkedin.com/in/savio-daniel-matos-marinho-746a94210)
