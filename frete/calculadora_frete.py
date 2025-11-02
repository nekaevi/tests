from __future__ import annotations
from typing import Final
from .exceptions import FreteInvalidoError


class CalculadoraFrete:
    """
    Calculadora de frete baseada no peso e na região de destino.

    Regras:
      - Sudeste: R$ 10,00 + R$ 2,00 por kg acima de 1 kg
      - Sul: R$ 15,00 + R$ 2,50 por kg acima de 1 kg
      - Centro-Oeste: R$ 20,00 + R$ 3,00 por kg acima de 1 kg
      - Outras regiões: R$ 30,00 + R$ 5,00 por kg acima de 1 kg
    """

    _REGIOES: Final[dict[str, tuple[float, float]]] = {
        "sudeste": (10.00, 2.00),
        "sul": (15.00, 2.50),
        "centro-oeste": (20.00, 3.00),
    }

    _CUSTO_FIXO_OUTRAS: Final[float] = 30.00
    _TAXA_OUTRAS: Final[float] = 5.00

    def calcular(self, peso_kg: float, regiao: str) -> float:
        """
        Calcula o valor do frete com base no peso e na região.
        Lança FreteInvalidoError se os argumentos forem inválidos.
        """

        self._validar_entrada(peso_kg, regiao)

        peso_adicional = max(0.0, peso_kg - 1.0)
        regiao_norm = regiao.strip().lower()

        if regiao_norm in self._REGIOES:
            custo_fixo, taxa = self._REGIOES[regiao_norm]
        else:
            custo_fixo, taxa = self._CUSTO_FIXO_OUTRAS, self._TAXA_OUTRAS

        return round(custo_fixo + taxa * peso_adicional, 2)

    def _validar_entrada(self, peso_kg: float, regiao: str) -> None:
        if peso_kg is None or peso_kg <= 0:
            raise FreteInvalidoError("O peso deve ser maior que zero.")

        if not isinstance(regiao, str) or not regiao.strip():
            raise FreteInvalidoError("A região é obrigatória e deve ser uma string válida.")
