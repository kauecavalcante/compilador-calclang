#!/bin/bash

# Script de teste completo do Compilador CalcLang 2.0

echo "=========================================="
echo "  TESTES DO COMPILADOR CalcLang 2.0"
echo "=========================================="
echo ""

# Cores para output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Contador de testes
TOTAL=0
PASSED=0
FAILED=0

# Função para testar
test_file() {
    local file=$1
    local should_pass=$2
    local description=$3

    TOTAL=$((TOTAL + 1))
    echo "=========================================="
    echo "TESTE $TOTAL: $description"
    echo "=========================================="
    echo "Arquivo: $file"
    echo ""

    python3 main.py "$file" "output_test_$TOTAL.py" -q

    if [ $? -eq 0 ]; then
        if [ "$should_pass" = "yes" ]; then
            echo -e "${GREEN}✓ PASSOU${NC} - Compilação bem-sucedida como esperado"
            PASSED=$((PASSED + 1))

            # Tenta executar código gerado
            echo ""
            echo "Executando código gerado..."
            python3 "output_test_$TOTAL.py"
            echo ""
        else
            echo -e "${RED}✗ FALHOU${NC} - Deveria ter dado erro mas passou"
            FAILED=$((FAILED + 1))
        fi
    else
        if [ "$should_pass" = "no" ]; then
            echo -e "${GREEN}✓ PASSOU${NC} - Erro detectado como esperado"
            PASSED=$((PASSED + 1))
        else
            echo -e "${RED}✗ FALHOU${NC} - Deveria ter passado mas deu erro"
            FAILED=$((FAILED + 1))
        fi
    fi

    echo ""
}

# Teste 1: Código válido básico
test_file "entrada.calc" "yes" "Código válido básico"

# Teste 2: Código com erro semântico
test_file "teste_erro.calc" "no" "Erro semântico - variável não declarada"

# Teste 3: Código completo
test_file "teste_completo.calc" "yes" "Programa completo com múltiplas operações"

# Criar teste adicional: divisão por zero
echo "# Teste divisão por zero" > teste_div_zero.calc
echo "SET a 10" >> teste_div_zero.calc
echo "DIV a 0" >> teste_div_zero.calc

test_file "teste_div_zero.calc" "no" "Divisão por zero"

# Criar teste adicional: redeclaração de variável
echo "# Teste redeclaração" > teste_redecl.calc
echo "SET x 10" >> teste_redecl.calc
echo "SET x 20" >> teste_redecl.calc
echo "PRINT x" >> teste_redecl.calc

test_file "teste_redecl.calc" "yes" "Redeclaração de variável (permitido)"

# Sumário
echo "=========================================="
echo "  SUMÁRIO DOS TESTES"
echo "=========================================="
echo "Total de testes: $TOTAL"
echo -e "Testes passados: ${GREEN}$PASSED${NC}"
echo -e "Testes falhados: ${RED}$FAILED${NC}"
echo ""

if [ $FAILED -eq 0 ]; then
    echo -e "${GREEN}✓ TODOS OS TESTES PASSARAM!${NC}"
    exit 0
else
    echo -e "${RED}✗ ALGUNS TESTES FALHARAM${NC}"
    exit 1
fi
