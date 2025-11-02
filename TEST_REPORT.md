# Relatório de Testes

Data: 2025-11-02
Repositório: Seguran-a (branch: main)
Caminho do projeto: `C:\Users\Usuario\Documents\Segurança\frete`

## 1) Objetivo
Gerar um relatório contendo os testes executados, seus resultados e a cobertura de código.

## 2) Ambiente
- OS: Windows (conforme ambiente do usuário)
- Python: 3.12.3 (conforme saída do coverage)
- Comando usado para executar os testes: `python -m pytest -q`

## 3) Comandos executados
- `python -m pytest -q`

## 4) Sumário dos resultados
- Testes executados: 13
- Resultado: todos passaram
- Saída resumida: `.............` (13 pontos, todos verdes)

## 5) Cobertura
Saída de coverage capturada durante a execução:

```
================================ tests coverage ================================ 
_______________ coverage: platform win32, python 3.12.3-final-0 ________________ 

Name                         Stmts   Miss  Cover   Missing
----------------------------------------------------------
frete\__init__.py                0      0   100%
frete\calculadora_frete.py      20      0   100%
frete\exceptions.py              2      0   100%
----------------------------------------------------------
TOTAL                           22      0   100%
```

Cobertura total: 100% (22 statements, 0 faltando)

## 6) Lista de testes (nome e objetivo)
Base: `tests/test_calculadora_frete.py`

1. test_calculo_sudeste_peso_1kg
   - Objetivo: verificar frete para Sudeste com 1.0 kg (valor fixo R$10.00).
2. test_calculo_sudeste_acima_1kg
   - Objetivo: verificar frete para Sudeste com 1.5 kg (10 + 0.5 * 2 = 11.00).
3. test_calculo_sul_peso_1kg
   - Objetivo: verificar frete para Sul com 1.0 kg (valor fixo R$15.00).
4. test_calculo_sul_acima_1kg
   - Objetivo: verificar frete para Sul com 2.0 kg (15 + 1 * 2.5 = 17.50).
5. test_calculo_centro_oeste_1kg
   - Objetivo: verificar frete para Centro-Oeste com 1.0 kg (valor fixo R$20.00).
6. test_calculo_centro_oeste_acima_1kg
   - Objetivo: verificar frete para Centro-Oeste com 3.0 kg (20 + 2 * 3 = 26.00).
7. test_calculo_outras_regioes
   - Objetivo: verificar frete para outras regiões (ex.: Nordeste) com 1.2 kg (30 + 0.2 * 5 = 31.00).

Erros/validações:
8. test_erro_peso_invalido (parametrizado para 0, -1, None)
   - Objetivo: assegurar que pesos inválidos levantem `FreteInvalidoError`.
9. test_erro_regiao_invalida (parametrizado para "", None, "   ")
   - Objetivo: assegurar que regiões inválidas levantem `FreteInvalidoError`.

Total de casos: 9 pontos lógicos (com parametrizações totalizando 13 assert checks). Todos passaram.

## 7) Saída bruta do pytest
(Execução realizada em: 2025-11-02)

```
.............                                                             [100%]
================================ tests coverage ================================ 
_______________ coverage: platform win32, python 3.12.3-final-0 ________________ 

Name                         Stmts   Miss  Cover   Missing
----------------------------------------------------------
frete\\__init__.py                0      0   100%
frete\\calculadora_frete.py      20      0   100%
frete\\exceptions.py              2      0   100%
----------------------------------------------------------
TOTAL                           22      0   100%
```

## 8) Observações / notas
- O motivo do erro inicial no `pyproject.toml` era a duplicação da chave `addopts` dentro de `[tool.pytest.ini_options]`. Corrigido combinando os flags em uma única string.
- O comportamento testado cobre as regras de cálculo implementadas em `frete/calculadora_frete.py` e valida entrada inválida via `FreteInvalidoError`.

## 9) Como reproduzir localmente
No PowerShell (Windows):

```powershell
cd C:\Users\Usuario\Documents\Segurança\frete
python -m pytest -q
```

Se quiser saída mais detalhada (locals):

```powershell
python -m pytest -q --showlocals
```

## 10) Sugestões (opcionais)
- Manter os parâmetros do pytest em `pyproject.toml` ou mover para `pytest.ini` se preferir separar as configurações.
- Adicionar testes de limite (peso exatamente 1.0, números muito grandes, tipos inesperados) para ampliar robustez.
- Integrar execução de testes em CI (GitHub Actions) para garantir regressões em PRs.

---
Relatório gerado automaticamente.
