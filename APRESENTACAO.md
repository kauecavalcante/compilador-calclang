# COMPILADOR CalcLang 2.0 - Documentação Técnica

## 1. Arquitetura da Solução

O compilador foi desenvolvido seguindo o modelo clássico de compilação em múltiplas fases:

```
Código Fonte (.calc)
        ↓
   [LEXER] → Tokens
        ↓
   [PARSER] → AST (Árvore Sintática)
        ↓
   [SEMANTIC] → Validação + Tabela de Símbolos
        ↓
   [TRANSLATOR] → Código Python (.py)
```

### Módulos Implementados

| Módulo | Arquivo | Responsabilidade |
|--------|---------|------------------|
| **Lexer** | `lexer.py` | Análise léxica - transforma código em tokens |
| **Parser** | `parser.py` | Análise sintática - verifica gramática e gera AST |
| **Semantic** | `semantic.py` | Análise semântica - valida significado e gerencia símbolos |
| **Translator** | `translator.py` | Geração de código - traduz AST para Python |
| **Main** | `main.py` | Orquestrador - integra todas as fases |

---

## 2. Fase 1: Análise Léxica (Lexer)

### Objetivo
Transformar o código fonte em uma sequência de **tokens** (unidades léxicas básicas).

### Tokens Reconhecidos

- **Palavras Reservadas**: `SET`, `ADD`, `SUB`, `MUL`, `DIV`, `PRINT`
- **Identificadores**: nomes de variáveis (apenas letras)
- **Números**: inteiros ou decimais
- **EOF**: fim de arquivo

### Estrutura de Dados

```python
@dataclass
class Token:
    type: TokenType      # Tipo do token
    value: str          # Valor literal
    line: int           # Linha no código fonte
    column: int         # Coluna no código fonte
```

### Exemplo de Tokenização

**Entrada:**
```
SET a 10
ADD a b
```

**Saída:**
```
Token(SET, 'SET', linha=1, col=1)
Token(IDENTIFIER, 'a', linha=1, col=5)
Token(NUMBER, '10', linha=1, col=7)
Token(ADD, 'ADD', linha=2, col=1)
Token(IDENTIFIER, 'a', linha=2, col=5)
Token(IDENTIFIER, 'b', linha=2, col=7)
Token(EOF, '', linha=2, col=8)
```

### Tratamento de Erros
- Caracteres inválidos
- Identificadores mal formados (ex: variável com números)
- Números mal formados (múltiplos pontos decimais)

---

## 3. Fase 2: Análise Sintática (Parser)

### Objetivo
Verificar se a sequência de tokens segue a **gramática** da linguagem e construir a **AST**.

### Gramática CalcLang 2.0

```
PROGRAMA    → INSTRUÇÃO*
INSTRUÇÃO   → SET_STMT | OP_STMT | PRINT_STMT

SET_STMT    → SET IDENTIFIER NUMBER
OP_STMT     → (ADD|SUB|MUL|DIV) OPERAND OPERAND
PRINT_STMT  → PRINT IDENTIFIER

OPERAND     → NUMBER | IDENTIFIER
```

### Estrutura de Dados - AST

A AST (Abstract Syntax Tree) representa a estrutura hierárquica do programa:

```python
@dataclass
class SetNode(ASTNode):
    variable: str
    value: Union[int, float]
    line: int

@dataclass
class OperationNode(ASTNode):
    operation: str              # ADD, SUB, MUL, DIV
    operand1: Union[str, int]  # variável ou número
    operand2: Union[str, int]  # variável ou número
    line: int

@dataclass
class PrintNode(ASTNode):
    variable: str
    line: int
```

### Exemplo de Parsing

**Entrada:**
```
SET a 10
PRINT a
```

**AST Gerada:**
```
[
  SetNode(variable='a', value=10, line=1),
  PrintNode(variable='a', line=2)
]
```

### Tratamento de Erros
- Estrutura sintática inválida
- Tokens inesperados
- Número incorreto de argumentos
- Ordem inválida de comandos

---

## 4. Fase 3: Análise Semântica

### Objetivo
Verificar o **significado** do programa e garantir consistência semântica.

### Tabela de Símbolos

A tabela de símbolos armazena todas as variáveis declaradas durante a compilação.

**Estrutura:**

| Campo | Tipo | Descrição |
|-------|------|-----------|
| `name` | str | Nome da variável |
| `value` | int/float | Valor da variável |
| `type` | str | Tipo de dado ('int' ou 'float') |
| `line_declared` | int | Linha onde foi declarada |

**Exemplo de Tabela:**

```
Nome            Valor      Tipo       Linha
------------------------------------------------
a               10         int        1
b               5          int        2
```

### Verificações Semânticas

1. **Variável não declarada**
   - Verifica se variáveis usadas foram previamente declaradas com `SET`

2. **Palavras reservadas como variáveis**
   - Impede uso de `SET`, `ADD`, etc. como nomes de variáveis

3. **Divisão por zero** (opcional)
   - Detecta divisões por zero em tempo de compilação

### Exemplo de Erro Semântico

**Entrada:**
```
ADD a 10
PRINT a
```

**Erro:**
```
Erro semântico na linha 1: variável 'a' não declarada
```

---

## 5. Fase 4: Geração de Código Python

### Objetivo
Traduzir a AST validada para código Python equivalente.

### Mapeamento de Instruções

| CalcLang | Python |
|----------|--------|
| `SET a 10` | `a = 10` |
| `ADD a b` | `print(a + b)` |
| `SUB a 5` | `print(a - 5)` |
| `MUL a b` | `print(a * b)` |
| `DIV a b` | `print(a / b)` |
| `PRINT a` | `print(a)` |

### Exemplo de Tradução Completa

**Entrada (entrada.calc):**
```
SET a 10
SET b 5
ADD a b
PRINT a
```

**Saída (saida.py):**
```python
# Código gerado pelo compilador CalcLang 2.0
# Tradução automática para Python

a = 10
b = 5
print(a + b)
print(a)
```

---

## 6. Decisões de Implementação

### 6.1 Linguagem de Implementação
- **Python 3**: escolhido pela facilidade de manipulação de estruturas de dados e legibilidade

### 6.2 Estruturas de Dados

| Estrutura | Justificativa |
|-----------|---------------|
| **Dataclasses** | Representação clara de Tokens e nós AST |
| **Enum** | Definição de tipos de tokens de forma segura |
| **Dict** | Tabela de símbolos com acesso O(1) |
| **List** | Armazenamento de tokens, AST e erros |

### 6.3 Tratamento de Erros

- Cada fase captura e reporta erros específicos
- Erros incluem **número da linha** para facilitar depuração
- Compilação interrompida ao primeiro erro (fail-fast)

### 6.4 Separação de Responsabilidades

Cada módulo tem uma responsabilidade única:
- **Lexer**: apenas reconhecimento léxico
- **Parser**: apenas validação sintática
- **Semantic**: apenas validação semântica
- **Translator**: apenas geração de código

---

## 7. Como Executar

### Instalação
Nenhuma dependência externa é necessária (Python puro).

### Uso Básico

```bash
# Compilar arquivo
python main.py entrada.calc

# Especificar arquivo de saída
python main.py entrada.calc saida.py

# Modo silencioso
python main.py entrada.calc -q
```

### Testes

```bash
# Teste com código válido
python main.py entrada.calc

# Teste com erro semântico
python main.py teste_erro.calc

# Teste completo
python main.py teste_completo.calc
```

### Executar Código Gerado

```bash
# Primeiro compila
python main.py entrada.calc saida.py

# Depois executa o código Python gerado
python saida.py
```

---

## 8. Respostas às Perguntas Conceituais

### a) Em qual fase do compilador ocorre a verificação de variável não declarada?

**Resposta:** Na **Análise Semântica** (Fase 3).

A verificação de variável não declarada é uma verificação **semântica**, pois envolve o **significado** do programa, não apenas sua estrutura sintática. O parser verifica se a sintaxe está correta (ex: `ADD` seguido de dois operandos), mas não sabe se esses operandos são válidos semanticamente. É a tabela de símbolos, mantida pelo analisador semântico, que rastreia quais variáveis foram declaradas e valida seu uso.

### b) Qual a diferença entre erro sintático e erro semântico neste contexto?

**Resposta:**

| Tipo | Definição | Exemplo |
|------|-----------|---------|
| **Erro Sintático** | Viola a gramática da linguagem (estrutura) | `SET a` (falta o número) |
| **Erro Semântico** | Estrutura correta, mas sem sentido lógico | `ADD a b` (sem declarar `a` antes) |

**Exemplo prático:**

```
# Erro SINTÁTICO
SET a           # Falta número - parser detecta

# Erro SEMÂNTICO
ADD a 10        # Sintaxe correta, mas 'a' não foi declarada - semântico detecta
```

### c) Qual o papel da tabela de símbolos em compiladores reais?

**Resposta:**

A tabela de símbolos é fundamental em compiladores reais, servindo para:

1. **Armazenar informações sobre identificadores**: variáveis, funções, tipos, constantes
2. **Verificar declarações**: se foram declaradas antes do uso
3. **Verificar escopo**: se variáveis estão acessíveis no contexto atual
4. **Análise de tipos**: garantir compatibilidade de tipos em operações
5. **Otimização**: informações sobre constantes permitem otimizações
6. **Geração de código**: endereços de memória, offsets, registradores

Em compiladores profissionais, a tabela de símbolos costuma ser implementada como uma estrutura hierárquica (pilha de tabelas hash) para suportar escopos aninhados.

### d) Como o projeto precisaria evoluir para suportar escopo (ex.: blocos ou funções)?

**Resposta:**

Para suportar escopo, seriam necessárias as seguintes mudanças:

**1. Gramática Estendida:**
```
FUNÇÃO     → DEF IDENTIFIER BLOCO
BLOCO      → BEGIN INSTRUÇÃO* END
```

**2. Tabela de Símbolos Hierárquica:**
```python
class ScopedSymbolTable:
    def __init__(self, parent_scope=None):
        self.symbols = {}
        self.parent = parent_scope  # Escopo pai

    def lookup(self, name):
        # Busca no escopo atual
        if name in self.symbols:
            return self.symbols[name]
        # Busca no escopo pai (recursivamente)
        elif self.parent:
            return self.parent.lookup(name)
        return None
```

**3. Pilha de Escopos:**
- Ao entrar em um bloco/função: empilha novo escopo
- Ao sair: desempilha e retorna ao escopo anterior

**4. Exemplo de Funcionamento:**
```
SET global 10

DEF funcao
BEGIN
    SET local 5
    ADD global local    # Acessa global do escopo pai
    PRINT local
END

PRINT global           # OK
PRINT local           # ERRO: 'local' não existe neste escopo
```

**5. Mudanças Necessárias no Código:**
- Lexer: novos tokens (`DEF`, `BEGIN`, `END`)
- Parser: reconhecer estruturas de blocos
- Semantic: implementar pilha de tabelas de símbolos
- Translator: gerar código Python com indentação correta

---

## 9. Estrutura Final do Projeto

```
calc_compiler/
│
├── lexer.py              # Análise léxica
├── parser.py             # Análise sintática
├── semantic.py           # Análise semântica + Tabela de símbolos
├── translator.py         # Geração de código Python
├── main.py               # Ponto de entrada do compilador
│
├── entrada.calc          # Exemplo de código válido
├── teste_erro.calc       # Teste com erro semântico
├── teste_completo.calc   # Teste completo de funcionalidades
│
├── saida.py              # Código Python gerado (após execução)
│
└── APRESENTACAO.md       # Esta documentação
```

---

## 10. Conclusão

O compilador CalcLang 2.0 implementa com sucesso as três fases fundamentais da compilação:

✓ **Análise Léxica** - Tokenização completa
✓ **Análise Sintática** - Validação gramatical e construção de AST
✓ **Análise Semântica** - Validação de significado e tabela de símbolos
✓ **Geração de Código** - Tradução para Python funcional

O projeto demonstra de forma didática como um compilador real funciona, com separação clara de responsabilidades, tratamento de erros robusto e código bem estruturado.

