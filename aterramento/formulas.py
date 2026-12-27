"""Fórmulas de resistência de aterramento usadas por todos os programas.

Unidades: rho em Ω.m, medidas em metros, área em m². O solo é considerado uniforme.
As fórmulas originais usam o raio do condutor. Aqui a entrada é o diâmetro,
por isso ln(4L/raio) aparece como ln(8L/d).
"""
import math


def haste_unica(rho, comprimento, diametro):
    """Haste vertical única (Dwight)."""
    return rho / (2 * math.pi * comprimento) * (math.log(8 * comprimento / diametro) - 1)


def hastes_em_linha(rho, n_hastes, comprimento, diametro, espacamento):
    """Hastes iguais em linha reta, com espaçamento uniforme."""
    if n_hastes == 1:
        return haste_unica(rho, comprimento, diametro)
    return rho / (2 * math.pi * n_hastes * comprimento) * (
        math.log(8 * comprimento / diametro) - 1
        + 2 * (comprimento / espacamento) * math.log(2 * n_hastes / math.pi)
    )


def condutor_horizontal(rho, comprimento, diametro, profundidade):
    """Condutor horizontal enterrado (Dwight)."""
    return rho / (2 * math.pi * comprimento) * (
        math.log(4 * comprimento / diametro)
        + math.log(comprimento / profundidade)
        - 2 + 2 * profundidade / comprimento
    )


def malha(rho, area, comprimento_total, profundidade):
    """Malha de aterramento (Sverak, IEEE Std 80)."""
    return rho * (
        1 / comprimento_total
        + 1 / math.sqrt(20 * area) * (1 + 1 / (1 + profundidade * math.sqrt(20 / area)))
    )
