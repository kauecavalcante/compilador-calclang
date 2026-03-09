# Respostas às Perguntas Conceituais Obrigatórias

## a) Em qual fase do compilador ocorre a verificação de variável não declarada?

### Resposta:
A verificação de variável não declarada ocorre na **FASE 3: ANÁLISE SEMÂNTICA**.

### Justificativa:

A análise semântica é responsável por verificar o **significado** do programa, não apenas sua estrutura. Embora o parser possa validar que a sintaxe está correta (por exemplo, `ADD operando1 operando2`), ele não verifica se esses operandos fazem sentido semanticamente.

É a **Tabela de Símbolos**, mantida pelo analisador semântico, que rastreia:
- Quais variáveis foram declaradas
- Onde foram declaradas (linha)
- Seus valores e tipos

Quando o analisador semântico encontra o uso de uma variável (por exemplo, em `ADD a b`), ele consulta a tabela de símbolos para verificar se essa variável foi previamente declarada com `SET`.

### Demonstração no código:

**Arquivo: semantic.py (linhas relevantes)**
```python
def check_variable_declared(self, name: str, line: int) -> bool:
    """Verifica se uma variável foi declarada"""
    if not self.symbol_table.exists(name):
        self.error(f"Erro semântico na linha {line}: variável '{name}' não declarada")
        return False
    return True
```

### Exemplo prático:

**Código com erro:**
```
ADD a 10
```

**Processamento:**
1. **Análise Léxica**: ✓ Tokens reconhecidos corretamente
   - `ADD`, `IDENTIFIER:a`, `NUMBER:10`

2. **Análise Sintática**: ✓ Gramática válida
   - Estrutura correta: `OPERAÇÃO OPERANDO OPERANDO`

3. **Análise Semântica**: ✗ Erro detectado
   - Consulta tabela de símbolos
   - Variável `a` não encontrada
   - **ERRO**: "Erro semântico na linha 1: variável 'a' não declarada"

---

## b) Qual a diferença entre erro sintático e erro semântico neste contexto?

### Resposta:

| Aspecto | Erro Sintático | Erro Semântico |
|---------|----------------|----------------|
| **Definição** | Viola a gramática/estrutura da linguagem | Estrutura correta, mas sem sentido lógico |
| **Fase de detecção** | Análise Sintática (Parser) | Análise Semântica |
| **O que verifica** | Ordem e forma dos tokens | Significado e consistência |
| **Exemplo** | `SET a` (falta número) | `ADD a 10` (sem declarar `a`) |

### Explicação Detalhada:

**ERRO SINTÁTICO:**
- Ocorre quando o código não segue a **gramática** definida
- É como escrever uma frase gramaticalmente incorreta em português
- O compilador não consegue "entender" a estrutura

**ERRO SEMÂNTICO:**
- Ocorre quando o código está sintaticamente correto, mas não faz **sentido lógico**
- É como escrever uma frase gramaticalmente correta mas sem sentido: "O número comeu a ideia verde"
- O compilador entende a estrutura, mas identifica inconsistência no significado

### Exemplos Práticos:

#### Exemplo 1: Erro Sintático
```
SET a
```

**Problema:** Gramática `SET IDENTIFIER NUMBER` não foi respeitada (falta NUMBER)

**Detecção:**
```
Erro sintático na linha 1: Esperado NUMBER após nome da variável, mas encontrado EOF
```

**Fase:** Parser detecta ao tentar fazer match com a regra gramatical

#### Exemplo 2: Erro Semântico
```
ADD a 10
PRINT a
```

**Problema:** Estrutura correta (`ADD OPERANDO OPERANDO` e `PRINT IDENTIFIER`), mas variável `a` não foi declarada

**Detecção:**
```
Erro semântico na linha 1: variável 'a' não declarada
Erro semântico na linha 2: variável 'a' não declarada
```

**Fase:** Analisador semântico detecta ao consultar tabela de símbolos

#### Exemplo 3: Comparação Lado a Lado

| Código | Tipo de Erro | Por quê? |
|--------|--------------|----------|
| `SET 10 a` | Sintático | Ordem errada (esperado: SET ID NUM) |
| `SET a 10`<br>`SET a 20` | Nenhum | Redeclaração permitida nesta linguagem |
| `PRINT 10` | Sintático | PRINT aceita apenas IDENTIFIER |
| `SET ADD 10` | Semântico* | ADD é palavra reservada |
| `ADD a` | Sintático | Falta segundo operando |

*Nota: Dependendo da implementação, usar palavra reservada como variável pode ser detectado no lexer ou no semantic. Nesta implementação, é detectado no semantic.

### Analogia:

Imagine escrever uma receita de bolo:

**Erro Sintático:**
```
"Adicione farinha a" (frase incompleta)
```

**Erro Semântico:**
```
"Adicione farinha que não foi comprada" (frase completa, mas ingrediente não disponível)
```

---

## c) Qual o papel da tabela de símbolos em compiladores reais?

### Resposta:

A tabela de símbolos é uma das estruturas de dados mais importantes em compiladores, servindo como **banco de dados centralizado** de informações sobre todos os identificadores do programa.

### Funções Principais:

#### 1. Armazenamento de Identificadores
- Variáveis locais e globais
- Funções e procedimentos
- Classes e objetos
- Constantes
- Tipos definidos pelo usuário
- Parâmetros de funções
- Labels

#### 2. Verificação de Declarações
```python
# Verifica se variável foi declarada antes do uso
if symbol_table.exists(variable_name):
    # OK, pode usar
else:
    # ERRO: variável não declarada
```

#### 3. Gerenciamento de Escopo
```
Escopo Global
    └── função main()
            ├── variável x (local)
            └── if block
                    └── variável y (local do bloco)
```

Compiladores reais usam **pilha de tabelas de símbolos** para escopos aninhados.

#### 4. Análise de Tipos
```python
int a = 10;
string b = "hello";
a = b;  // ERRO: tipos incompatíveis
```

A tabela armazena o tipo de cada variável e permite verificação de compatibilidade.

#### 5. Alocação de Memória
```python
Symbol {
    name: "x",
    type: "int",
    size: 4,          // bytes
    offset: 0,        // posição na pilha
    register: "R1"    // registrador alocado
}
```

#### 6. Otimização
- **Constant propagation**: Se `x = 5` e nunca muda, substitui `y = x * 2` por `y = 10`
- **Dead code elimination**: Variáveis nunca usadas podem ser removidas
- **Register allocation**: Variáveis mais usadas ficam em registradores

#### 7. Geração de Código
Durante geração de código assembly/máquina:
```assembly
; Carregar variável 'x' do offset 0
LOAD R1, [BP+0]

; Somar com variável 'y' do offset 4
ADD R1, [BP+4]

; Armazenar em 'z' no offset 8
STORE [BP+8], R1
```

### Estrutura em Compiladores Reais:

```python
class Symbol:
    name: str              # Nome do identificador
    type: Type             # Tipo (int, float, custom, etc.)
    scope: Scope           # Escopo onde foi declarado
    offset: int            # Posição na memória/pilha
    size: int              # Tamanho em bytes
    is_constant: bool      # Se é constante
    initial_value: Any     # Valor inicial
    used: bool             # Se foi usado (para otimização)
    line_declared: int     # Linha da declaração

class SymbolTable:
    symbols: Dict[str, Symbol]
    parent: SymbolTable    # Tabela do escopo pai
    children: List[SymbolTable]  # Tabelas dos escopos filhos
```

### Exemplo Real - Compilador C:

```c
int global = 10;

int main() {
    int local = 5;

    if (local > 0) {
        int block_var = 3;
        printf("%d", global + local + block_var);
    }

    // block_var não existe aqui
}
```

**Tabela de Símbolos Resultante:**

```
Escopo Global:
├── global (int, offset=0, value=10)
└── main (function, return=int)

Escopo main():
├── local (int, offset=-4, value=5)
└── Escopo if:
    └── block_var (int, offset=-8, value=3)
```

### Comparação com CalcLang 2.0:

| Recurso | CalcLang 2.0 | Compilador Real (C/Java) |
|---------|--------------|--------------------------|
| Escopo | Apenas global | Global + local + blocos |
| Tipos | int/float apenas | Múltiplos tipos + custom |
| Funções | Não | Sim |
| Otimização | Não | Sim |
| Múltiplos arquivos | Não | Sim |

### Implementação em CalcLang 2.0:

**semantic.py:**
```python
class SymbolTable:
    def __init__(self):
        self.symbols: Dict[str, Symbol] = {}

    def declare(self, name: str, value: Union[int, float], line: int):
        self.symbols[name] = Symbol(name, value, line)

    def lookup(self, name: str) -> Optional[Symbol]:
        return self.symbols.get(name)
```

Simples, mas contém os elementos fundamentais:
- **Declaração** de símbolos
- **Lookup** (busca)
- **Verificação** de existência

---

## d) Como o projeto precisaria evoluir para suportar escopo (ex.: blocos ou funções)?

### Resposta:

Para suportar escopo, o projeto precisa de mudanças significativas em **todas as fases** do compilador.

---

### 1. EXTENSÃO DA GRAMÁTICA

#### Gramática Atual (CalcLang 2.0):
```
PROGRAMA    → INSTRUÇÃO*
INSTRUÇÃO   → SET | OPERAÇÃO | PRINT
```

#### Gramática Estendida (CalcLang 3.0 com Escopo):
```
PROGRAMA    → INSTRUÇÃO*

INSTRUÇÃO   → SET | OPERAÇÃO | PRINT | FUNÇÃO | BLOCO

FUNÇÃO      → DEF IDENTIFIER BLOCO

BLOCO       → BEGIN INSTRUÇÃO* END

SET         → SET IDENTIFIER NUMBER

PRINT       → PRINT IDENTIFIER
```

#### Exemplo de Código:
```
# Variável global
SET global 10

# Definição de função
DEF minha_funcao
BEGIN
    SET local 5
    ADD global local    # Acessa global do escopo pai
    PRINT local
END

# Bloco condicional
BEGIN
    SET temp 100
    PRINT temp
END

PRINT global    # OK
PRINT local     # ERRO: local não existe neste escopo
PRINT temp      # ERRO: temp não existe neste escopo
```

---

### 2. MODIFICAÇÕES NO LEXER

#### Novos Tokens:
```python
class TokenType(Enum):
    # ... tokens existentes ...

    # Novos tokens
    DEF = "DEF"        # Definição de função
    BEGIN = "BEGIN"    # Início de bloco
    END = "END"        # Fim de bloco
    RETURN = "RETURN"  # Retorno de função
```

#### Atualização da lista de palavras reservadas:
```python
KEYWORDS = {
    'SET', 'ADD', 'SUB', 'MUL', 'DIV', 'PRINT',
    'DEF', 'BEGIN', 'END', 'RETURN'  # Novos
}
```

---

### 3. MODIFICAÇÕES NO PARSER

#### Novos Nós da AST:
```python
@dataclass
class FunctionDefNode(ASTNode):
    name: str
    body: List[ASTNode]  # Instruções dentro da função
    line: int

@dataclass
class BlockNode(ASTNode):
    statements: List[ASTNode]
    line: int

@dataclass
class ReturnNode(ASTNode):
    value: Union[str, int, float]
    line: int
```

#### Novos métodos de parsing:
```python
class Parser:
    # ... métodos existentes ...

    def parse_function_def(self) -> FunctionDefNode:
        """Analisa definição de função"""
        line = self.current_token.line
        self.expect(TokenType.DEF)

        name = self.expect(TokenType.IDENTIFIER).value
        block = self.parse_block()

        return FunctionDefNode(name=name, body=block.statements, line=line)

    def parse_block(self) -> BlockNode:
        """Analisa bloco BEGIN...END"""
        line = self.current_token.line
        self.expect(TokenType.BEGIN)

        statements = []
        while self.current_token.type != TokenType.END:
            stmt = self.parse_statement()
            statements.append(stmt)

        self.expect(TokenType.END)
        return BlockNode(statements=statements, line=line)
```

---

### 4. MODIFICAÇÕES NO SEMANTIC (MAIS IMPORTANTE)

#### Tabela de Símbolos Hierárquica:

```python
class ScopedSymbolTable:
    """Tabela de símbolos com suporte a escopo"""

    def __init__(self, scope_name: str, scope_level: int, parent_scope=None):
        self.scope_name = scope_name      # Ex: 'global', 'function:foo', 'block:1'
        self.scope_level = scope_level    # Nível de aninhamento (0=global)
        self.symbols: Dict[str, Symbol] = {}
        self.parent = parent_scope        # Escopo pai

    def declare(self, name: str, value: Union[int, float], line: int):
        """Declara variável no escopo ATUAL"""
        if name in self.symbols:
            # Redeclaração no mesmo escopo
            self.symbols[name].value = value
        else:
            self.symbols[name] = Symbol(name, value, line)

    def lookup(self, name: str, current_scope_only: bool = False) -> Optional[Symbol]:
        """
        Busca variável no escopo atual e pais

        Args:
            name: nome da variável
            current_scope_only: se True, busca apenas no escopo atual
        """
        # Busca no escopo atual
        if name in self.symbols:
            return self.symbols[name]

        # Busca no escopo pai (recursivamente)
        if not current_scope_only and self.parent:
            return self.parent.lookup(name)

        return None

    def __repr__(self):
        return f"<{self.scope_name} (level {self.scope_level})>"
```

#### Gerenciador de Escopos:

```python
class SemanticAnalyzer:
    def __init__(self, ast: List[ASTNode]):
        self.ast = ast
        self.errors = []

        # Escopo global inicial
        self.current_scope = ScopedSymbolTable(
            scope_name='global',
            scope_level=0,
            parent_scope=None
        )

    def enter_scope(self, scope_name: str):
        """Entra em novo escopo (função ou bloco)"""
        new_scope = ScopedSymbolTable(
            scope_name=scope_name,
            scope_level=self.current_scope.scope_level + 1,
            parent_scope=self.current_scope
        )
        self.current_scope = new_scope
        print(f"ENTER: {self.current_scope}")

    def exit_scope(self):
        """Sai do escopo atual, voltando ao pai"""
        print(f"EXIT:  {self.current_scope}")
        self.current_scope = self.current_scope.parent

    def analyze_function_def(self, node: FunctionDefNode):
        """Analisa definição de função"""
        # Entra no escopo da função
        self.enter_scope(f'function:{node.name}')

        # Analisa corpo da função
        for stmt in node.body:
            self.analyze_node(stmt)

        # Sai do escopo
        self.exit_scope()

    def analyze_block(self, node: BlockNode):
        """Analisa bloco"""
        # Entra em novo escopo
        self.enter_scope(f'block:{node.line}')

        # Analisa instruções
        for stmt in node.statements:
            self.analyze_node(stmt)

        # Sai do escopo
        self.exit_scope()
```

---

### 5. EXEMPLO COMPLETO DE FUNCIONAMENTO

#### Código Fonte:
```
SET global 10

DEF funcao
BEGIN
    SET local 5
    ADD global local
    PRINT local
END

PRINT global
PRINT local    # ERRO!
```

#### Processamento Semântico:

```
1. Inicializa escopo global

   <global (level 0)>
   └── global = 10

2. Encontra DEF funcao → entra em novo escopo

   <global (level 0)>
   ├── global = 10
   └── <function:funcao (level 1)>
       └── local = 5

3. Dentro da função:
   - SET local 5    → declara no escopo atual (function:funcao)
   - ADD global local
       ↳ Busca 'global': não está em function:funcao
       ↳ Busca no pai (global): ENCONTRADO ✓
       ↳ Busca 'local': está em function:funcao ✓
   - PRINT local    → encontrado no escopo atual ✓

4. Sai da função (END)

   <global (level 0)>
   └── global = 10

5. PRINT global    → encontrado ✓

6. PRINT local
   ↳ Busca 'local': não está em global
   ↳ Não há escopo pai
   ↳ ERRO: variável 'local' não declarada ✗
```

---

### 6. MODIFICAÇÕES NO TRANSLATOR

#### Geração de Código com Escopo:

```python
class PythonTranslator:
    def __init__(self, ast: List[ASTNode]):
        self.ast = ast
        self.indent_level = 0

    def indent(self) -> str:
        """Retorna string de indentação"""
        return "    " * self.indent_level

    def translate_function_def(self, node: FunctionDefNode) -> str:
        """Traduz função para Python"""
        lines = []

        # Definição da função
        lines.append(f"{self.indent()}def {node.name}():")

        # Corpo da função (com indentação)
        self.indent_level += 1
        for stmt in node.body:
            lines.append(self.translate_node(stmt))
        self.indent_level -= 1

        return '\n'.join(lines)

    def translate_block(self, node: BlockNode) -> str:
        """Traduz bloco para Python"""
        lines = []

        for stmt in node.statements:
            lines.append(self.translate_node(stmt))

        return '\n'.join(lines)
```

#### Código Gerado:
```python
# Código gerado pelo compilador CalcLang 3.0

global_var = 10

def funcao():
    local = 5
    print(global_var + local)
    print(local)

print(global_var)
```

---

### 7. RESUMO DAS MUDANÇAS NECESSÁRIAS

| Módulo | Mudanças |
|--------|----------|
| **Lexer** | Novos tokens: DEF, BEGIN, END, RETURN |
| **Parser** | Novos nós AST: FunctionDefNode, BlockNode<br>Novos métodos: parse_function_def(), parse_block() |
| **Semantic** | Tabela hierárquica: ScopedSymbolTable<br>Gerenciamento: enter_scope(), exit_scope()<br>Lookup recursivo em escopos pais |
| **Translator** | Suporte a indentação<br>Geração de funções Python |

---

### 8. DESAFIOS ADICIONAIS

Para um compilador completo com escopo, também seria necessário:

1. **Passagem de parâmetros**
   ```
   DEF soma a b
   BEGIN
       ADD a b
   END
   ```

2. **Retorno de valores**
   ```
   DEF calcular
   BEGIN
       SET result 42
       RETURN result
   END
   ```

3. **Chamada de funções**
   ```
   SET x soma(10, 20)
   ```

4. **Escopo de bloco condicional/loop**
   ```
   IF a > 10
   BEGIN
       SET temp 5
   END
   ```

5. **Variáveis globais explícitas**
   ```
   DEF funcao
   BEGIN
       GLOBAL x    # Acessa x global
       SET x 100   # Modifica global, não cria local
   END
   ```

---

**Conclusão:** Suportar escopo transforma um compilador simples em um compilador intermediário, exigindo mudanças profundas em todas as fases. A tabela de símbolos hierárquica é o componente central dessa evolução.
