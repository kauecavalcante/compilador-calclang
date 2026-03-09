# Compilador CalcLang 2.0

Compilador completo para a linguagem CalcLang 2.0 com análise léxica, sintática, semântica e geração de código Python.

## Características

- ✅ Análise Léxica (Lexer)
- ✅ Análise Sintática (Parser)
- ✅ Análise Semântica com Tabela de Símbolos
- ✅ Geração de Código Python
- ✅ Tratamento de erros com indicação de linha
- ✅ Suporte a comentários

## Instalação

Nenhuma dependência externa é necessária. Apenas Python 3.6+ instalado.

```bash
git clone <repositorio>
cd calc_compiler
```

## Uso Rápido

### Compilar um arquivo

```bash
python main.py entrada.calc
```

Isso gera o arquivo `saida.py` com o código Python equivalente.

### Especificar arquivo de saída

```bash
python main.py entrada.calc meu_programa.py
```

### Modo silencioso (apenas erros)

```bash
python main.py entrada.calc -q
```

### Executar código gerado

```bash
python main.py entrada.calc saida.py
python saida.py
```

## Sintaxe da Linguagem CalcLang 2.0

### Declaração de variável
```
SET nome numero
```
Exemplo: `SET a 10`

### Operações aritméticas
```
ADD operando1 operando2
SUB operando1 operando2
MUL operando1 operando2
DIV operando1 operando2
```
Exemplos:
```
ADD a 5      # adiciona a + 5
SUB a b      # subtrai a - b
MUL 10 20    # multiplica 10 * 20
DIV a 2      # divide a / 2
```

### Impressão
```
PRINT variavel
```
Exemplo: `PRINT a`

### Comentários
```
# Isto é um comentário
```

## Exemplo Completo

**Arquivo: exemplo.calc**
```
# Programa exemplo
SET a 10
SET b 5

ADD a b
SUB a 3
MUL b 2

PRINT a
PRINT b
```

**Compilar:**
```bash
python main.py exemplo.calc
```

**Código Python gerado (saida.py):**
```python
# Código gerado pelo compilador CalcLang 2.0
# Tradução automática para Python

a = 10
b = 5
print(a + b)
print(a - 3)
print(b * 2)
print(a)
print(b)
```

**Executar:**
```bash
python saida.py
```

**Saída:**
```
15
7
10
10
5
```

## Estrutura do Projeto

```
calc_compiler/
├── lexer.py              # Análise léxica
├── parser.py             # Análise sintática
├── semantic.py           # Análise semântica
├── translator.py         # Geração de código
├── main.py               # Programa principal
├── entrada.calc          # Exemplo de entrada
├── teste_erro.calc       # Teste com erro
├── teste_completo.calc   # Teste completo
├── README.md             # Este arquivo
└── APRESENTACAO.md       # Documentação completa
```

## Testes Incluídos

### Teste 1: Código válido
```bash
python main.py entrada.calc
```

### Teste 2: Erro semântico (variável não declarada)
```bash
python main.py teste_erro.calc
```

### Teste 3: Programa completo
```bash
python main.py teste_completo.calc
```

## Regras da Linguagem

1. Variáveis devem ser declaradas antes do uso com `SET`
2. Nomes de variáveis contêm apenas letras
3. Palavras reservadas não podem ser usadas como variáveis
4. Operações não modificam automaticamente os operandos
5. `PRINT` aceita apenas variáveis declaradas

## Tratamento de Erros

O compilador detecta e reporta três tipos de erros:

### Erro Léxico
```
Erro léxico na linha 1, coluna 5: Caractere desconhecido: '@'
```

### Erro Sintático
```
Erro sintático na linha 2: Esperado NUMBER após nome da variável
```

### Erro Semântico
```
Erro semântico na linha 3: variável 'x' não declarada
```

## Ajuda

```bash
python main.py --help
```

## Documentação Completa

Para documentação completa sobre arquitetura, implementação e respostas às perguntas conceituais, consulte:

```bash
cat APRESENTACAO.md
```

## Licença

MIT License
