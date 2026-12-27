import math

import formulas

print("=" * 50)
print("CALCULADORA DE RESISTÊNCIA DE ATERRAMENTO")
print("=" * 50)

print("\nSelecione o tipo de eletrodo de aterramento:")
print("1 - Haste vertical única")
print("2 - Múltiplas hastes em linha")
print("3 - Condutor horizontal enterrado")
print("4 - Aterramento em malha")

opcao = input("\nDigite o número da opção desejada: ")

# Constante - Resistividade do solo (Ω.m)
resistividade_solo = float(input("\nDigite a resistividade do solo (Ω.m): "))

def haste_vertical_unica():
    print("\n--- Haste Vertical Única ---")
    comprimento = float(input("Comprimento da haste (m): "))
    diametro = float(input("Diâmetro da haste (m): "))
    
    R = formulas.haste_unica(resistividade_solo, comprimento, diametro)
    
    return R, comprimento, diametro

def multiplas_hastes_linha():
    print("\n--- Múltiplas Hastes em Linha ---")
    n_hastes = int(input("Número de hastes: "))
    comprimento = float(input("Comprimento de cada haste (m): "))
    diametro = float(input("Diâmetro das hastes (m): "))
    espacamento = float(input("Espaçamento entre hastes (m): "))
    
    R = formulas.hastes_em_linha(resistividade_solo, n_hastes, comprimento, diametro, espacamento)
    
    return R, n_hastes, comprimento, diametro, espacamento

def condutor_horizontal():
    print("\n--- Condutor Horizontal ---")
    comprimento = float(input("Comprimento do condutor (m): "))
    diametro = float(input("Diâmetro do condutor (m): "))
    profundidade = float(input("Profundidade de enterramento (m): "))
    
    R = formulas.condutor_horizontal(resistividade_solo, comprimento, diametro, profundidade)
    
    return R, comprimento, diametro, profundidade

def malha_aterramento():
    print("\n--- Malha de Aterramento ---")
    area = float(input("Área da malha (m²): "))
    comprimento_total = float(input("Comprimento total dos condutores (m): "))
    profundidade = float(input("Profundidade da malha (m): "))
    
    R = formulas.malha(resistividade_solo, area, comprimento_total, profundidade)
    
    return R, area, comprimento_total, profundidade

# Execução do cálculo baseado na opção escolhida
try:
    resistencia = 0
    config = ""
    detalhes = {}
    
    if opcao == "1":
        resistencia, comprimento, diametro = haste_vertical_unica()
        config = "Haste vertical única"
        detalhes = {"comprimento": comprimento, "diametro": diametro}
    elif opcao == "2":
        resistencia, n_hastes, comprimento, diametro, espacamento = multiplas_hastes_linha()
        config = "Múltiplas hastes em linha"
        detalhes = {"n_hastes": n_hastes, "comprimento": comprimento, "diametro": diametro, "espacamento": espacamento}
    elif opcao == "3":
        resistencia, comprimento, diametro, profundidade = condutor_horizontal()
        config = "Condutor horizontal"
        detalhes = {"comprimento": comprimento, "diametro": diametro, "profundidade": profundidade}
    elif opcao == "4":
        resistencia, area, comprimento_total, profundidade = malha_aterramento()
        config = "Malha de aterramento"
        detalhes = {"area": area, "comprimento_total": comprimento_total, "profundidade": profundidade}
    else:
        print("Opção inválida!")
        exit()
    
    print("\n" + "=" * 50)
    print("RESULTADO DO CÁLCULO")
    print("=" * 50)
    print(f"Configuração: {config}")
    print(f"Resistividade do solo: {resistividade_solo} Ω.m")
    print(f"Resistência de aterramento calculada: {resistencia:.2f} Ω")
    
    # Verificação conforme norma
    print(f"\n--- ANÁLISE CONFORME NORMAS ---")
    
    if resistencia <= 1.0:
        print("✅ ATENDE: Sistemas de equipamentos sensíveis (≤ 1 Ω)")
        status = "ATENDE"
    elif resistencia <= 5.0:
        print("✅ ATENDE: Sistemas de telecomunicações (≤ 5 Ω)")
        status = "ATENDE"
    elif resistencia <= 10.0:
        print("✅ ATENDE: Sistemas de potência e para-raios (≤ 10 Ω)")
        status = "ATENDE"
    else:
        print("❌ NÃO ATENDE: Resistência acima dos limites normativos (> 10 Ω)")
        status = "NÃO ATENDE"
    
    # Mostrar cálculo detalhado
    print(f"\n--- DETALHES DO CÁLCULO ---")
    if opcao == "1":
        L = detalhes["comprimento"]
        d = detalhes["diametro"]
        parte1 = resistividade_solo / (2 * math.pi * L)
        parte2 = math.log((8 * L) / d) - 1
        print(f"Fórmula: R = (ρ / (2πL)) × [ln(8L/d) - 1]")
        print(f"R = ({resistividade_solo} / (2×π×{L})) × [ln(8×{L}/{d}) - 1]")
        print(f"R = ({resistividade_solo} / {2*math.pi*L:.2f}) × [ln({8*L/d:.1f}) - 1]")
        print(f"R = {parte1:.2f} × [{math.log(8*L/d):.2f} - 1]")
        print(f"R = {parte1:.2f} × {parte2:.2f}")
        print(f"R = {resistencia:.2f} Ω")
    
    elif opcao == "2":
        L = detalhes["comprimento"]
        d = detalhes["diametro"]
        n = detalhes["n_hastes"]
        s = detalhes["espacamento"]
        parte1 = resistividade_solo / (2 * math.pi * n * L)
        parte2 = math.log(8 * L / d) - 1
        parte3 = 2 * (L / s) * math.log(2 * n / math.pi) if n > 1 else 0
        print("Fórmula: R = (ρ / (2πnL)) × [ln(8L/d) - 1 + 2(L/s) × ln(2n/π)]")
        print(f"R = {parte1:.2f} × [{parte2:.2f} + {parte3:.2f}]")
        print(f"R = {resistencia:.2f} Ω")
    
    # Sugestões de melhoria
    if resistencia > 10.0:
        print(f"\n--- SUGESTÕES PARA REDUZIR A RESISTÊNCIA ---")
        if opcao == "1":
            print(f"• Adicionar mais hastes em paralelo")
            print(f"• Aumentar comprimento da haste para 4-6m")
            print(f"• Usar haste de maior diâmetro")
        elif opcao == "2":
            print(f"• Aumentar número de hastes para {detalhes['n_hastes'] + 2}")
            print(f"• Aumentar comprimento das hastes para 3-4m")
            print(f"• Aumentar espaçamento entre hastes")
        elif opcao == "3":
            print(f"• Aumentar comprimento do condutor para {detalhes['comprimento'] * 1.5:.1f}m")
            print(f"• Enterrar em maior profundidade (0.8-1.0m)")
            print(f"• Adicionar hastes verticais nos extremos")
        elif opcao == "4":
            print(f"• Aumentar área da malha para {detalhes['area'] * 1.5:.1f}m²")
            print(f"• Aumentar comprimento dos condutores")
            print(f"• Adicionar hastes verticais nos cantos")
        
        print(f"• Aplicar tratamento químico no solo (eletrodos químicos)")
        print(f"• Usar aterramento profundo (hastes de 6-12m)")
        print(f"• Considerar uso de composto eletrocondutor")
    
    # Mostrar próximo passo para atingir ≤ 10 Ω
    if resistencia > 10.0 and opcao == "2":
        L, d, s = detalhes["comprimento"], detalhes["diametro"], detalhes["espacamento"]
        for n in range(detalhes["n_hastes"] + 1, 1001):
            estimada = formulas.hastes_em_linha(resistividade_solo, n, L, d, s)
            if estimada <= 10.0:
                print(f"\n--- PARA ATINGIR ≤ 10 Ω ---")
                print(f"Número mínimo de hastes necessárias: {n}")
                print(f"Resistência estimada com {n} hastes: {estimada:.2f} Ω")
                break
    
except ValueError:
    print("Erro: Digite valores numéricos válidos!")
except Exception as e:
    print(f"Erro inesperado: {e}")

'''print("\n" + "=" * 50)
print("Observações importantes:")
print("- Cálculo para projeto preliminar")
print("- Validação requer medição in loco")
print("- Consulte NBR 5419 e IEEE Std 80")
print("=" * 50)'''