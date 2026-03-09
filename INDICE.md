# Índice da Documentação - Compilador CalcLang 2.0

## 📂 Estrutura do Projeto

```
calc_compiler/
│
├── 📄 Código Fonte (Módulos do Compilador)
│   ├── lexer.py              # Análise léxica (tokenização)
│   ├── parser.py             # Análise sintática (gramática + AST)
│   ├── semantic.py           # Análise semântica (tabela de símbolos)
│   ├── translator.py         # Geração de código Python
│   └── main.py               # Orquestrador principal
│
├── 📝 Arquivos de Teste
│   ├── entrada.calc          # Exemplo básico de código válido
│   ├── teste_erro.calc       # Teste de erro semântico
│   ├── teste_completo.calc   # Teste completo de funcionalidades
│   └── testar_tudo.sh        # Script automático de testes
│
├── 📚 Documentação
│   ├── LEIA_ME_PRIMEIRO.txt         # Guia de início rápido
│   ├── README.md                     # Guia de uso
│   ├── APRESENTACAO.md               # Documentação técnica completa
│   ├── RESPOSTAS_CONCEITUAIS.md     # Respostas às perguntas conceituais
│   └── INDICE.md                     # Este arquivo
│
└── 📦 Arquivos Gerados (após execução)
    └── saida.py              # Código Python gerado pelo compilador
```

---

## 📖 Guia de Leitura

### Para Começar (5 minutos)
1. **LEIA_ME_PRIMEIRO.txt** - Leia primeiro para início rápido
   - Como executar
   - Estrutura do projeto
   - Comandos principais

### Para Usar o Compilador (10 minutos)
2. **README.md** - Guia de uso completo
   - Como instalar
   - Sintaxe da linguagem
   - Exemplos práticos
   - Tratamento de erros

### Para Entender a Implementação (30 minutos)
3. **APRESENTACAO.md** - Documentação técnica completa
   - Arquitetura da solução
   - Explicação de cada fase (Lexer, Parser, Semantic, Translator)
   - Estruturas de dados utilizadas
   - Decisões de implementação
   - Exemplos com código

### Para Estudar os Conceitos (45 minutos)
4. **RESPOSTAS_CONCEITUAIS.md** - Respostas detalhadas
   - a) Onde ocorre verificação de variável não declarada?
   - b) Diferença entre erro sintático e semântico?
   - c) Papel da tabela de símbolos em compiladores reais?
   - d) Como suportar escopo (blocos/funções)?

---

## 🔍 Busca Rápida

### Preciso saber como...

| Tarefa | Onde Encontrar |
|--------|----------------|
| Executar o compilador | README.md → "Uso Rápido" |
| Entender análise léxica | APRESENTACAO.md → "Fase 1: Análise Léxica" |
| Entender análise sintática | APRESENTACAO.md → "Fase 2: Análise Sintática" |
| Entender tabela de símbolos | APRESENTACAO.md → "Fase 3: Análise Semântica" |
| Entender geração de código | APRESENTACAO.md → "Fase 4: Geração de Código" |
| Ver código do Lexer | lexer.py |
| Ver código do Parser | parser.py |
| Ver código do Semantic | semantic.py |
| Ver código do Translator | translator.py |
| Testar o compilador | testar_tudo.sh ou README.md |
| Responder pergunta a) | RESPOSTAS_CONCEITUAIS.md → "a)" |
| Responder pergunta b) | RESPOSTAS_CONCEITUAIS.md → "b)" |
| Responder pergunta c) | RESPOSTAS_CONCEITUAIS.md → "c)" |
| Responder pergunta d) | RESPOSTAS_CONCEITUAIS.md → "d)" |

---

## 🎯 Fluxo de Trabalho Recomendado

### 1. Primeiro Contato
```bash
# Leia o guia de início
cat LEIA_ME_PRIMEIRO.txt

# Execute um exemplo
python3 main.py entrada.calc
python3 saida.py
```

### 2. Entendimento do Uso
```bash
# Leia o README
cat README.md

# Teste com diferentes arquivos
python3 main.py teste_completo.calc
python3 main.py teste_erro.calc
```

### 3. Entendimento Técnico
```bash
# Leia a documentação completa
cat APRESENTACAO.md

# Execute cada módulo individualmente
python3 lexer.py
python3 parser.py
python3 semantic.py
python3 translator.py
```

### 4. Aprofundamento
```bash
# Estude os conceitos
cat RESPOSTAS_CONCEITUAIS.md

# Execute testes automatizados
./testar_tudo.sh
```

---

## 📊 Visão Geral dos Arquivos

| Arquivo | Linhas | Tamanho | Descrição |
|---------|--------|---------|-----------|
| **lexer.py** | ~220 | 5.6 KB | Análise léxica - converte código em tokens |
| **parser.py** | ~250 | 7.6 KB | Análise sintática - verifica gramática e cria AST |
| **semantic.py** | ~280 | 8.3 KB | Análise semântica - valida significado e tabela de símbolos |
| **translator.py** | ~150 | 4.3 KB | Geração de código - traduz AST para Python |
| **main.py** | ~250 | 7.6 KB | Orquestrador - integra todas as fases |
| **README.md** | ~200 | 3.7 KB | Guia de uso |
| **APRESENTACAO.md** | ~450 | 11 KB | Documentação técnica completa |
| **RESPOSTAS_CONCEITUAIS.md** | ~700 | 17 KB | Respostas detalhadas às perguntas |

**Total de código fonte:** ~1150 linhas
**Total de documentação:** ~1500 linhas

---

## 🎓 Conteúdo Educacional

### Conceitos Abordados

#### Análise Léxica
- Tokenização
- Reconhecimento de padrões
- Palavras reservadas vs identificadores
- Tratamento de números e comentários

#### Análise Sintática
- Gramática livre de contexto
- Árvore Sintática Abstrata (AST)
- Parsing top-down recursivo
- Detecção de erros sintáticos

#### Análise Semântica
- Tabela de símbolos
- Verificação de declarações
- Validação de tipos
- Detecção de erros semânticos

#### Geração de Código
- Tradução de AST
- Mapeamento de instruções
- Geração de código alvo

---

## 🧪 Testes Disponíveis

### Testes Manuais

**Teste 1: Código Válido**
```bash
python3 main.py entrada.calc
```

**Teste 2: Erro Semântico**
```bash
python3 main.py teste_erro.calc
```

**Teste 3: Código Completo**
```bash
python3 main.py teste_completo.calc
```

### Teste Automatizado
```bash
./testar_tudo.sh
```

Este script executa 5 testes automaticamente e reporta sucesso/falha.

---

## 🔧 Personalização

### Como Adicionar Novo Comando

**1. Lexer** - Adicionar token
```python
class TokenType(Enum):
    # ... tokens existentes ...
    NOVO = "NOVO"
```

**2. Parser** - Adicionar regra gramatical
```python
def parse_novo_statement(self):
    # implementação
```

**3. Semantic** - Adicionar validação
```python
def analyze_novo_node(self, node):
    # implementação
```

**4. Translator** - Adicionar geração
```python
def translate_novo_node(self, node):
    # implementação
```

---

## ❓ FAQ - Perguntas Frequentes

### O compilador detecta erros léxicos?
Sim! Tente criar um arquivo com caracteres inválidos.

### O compilador detecta erros sintáticos?
Sim! Tente `SET a` (sem número).

### O compilador detecta erros semânticos?
Sim! Tente usar variável não declarada.

### Posso redeclarar variáveis?
Sim, nesta implementação a redeclaração é permitida.

### Operações modificam variáveis?
Não, operações apenas imprimem o resultado.

### Como executar em modo silencioso?
```bash
python3 main.py entrada.calc -q
```

### Como especificar arquivo de saída?
```bash
python3 main.py entrada.calc meu_programa.py
```

---

## 📞 Suporte

Para dúvidas sobre o projeto, consulte:

1. **LEIA_ME_PRIMEIRO.txt** - Início rápido
2. **README.md** - Dúvidas básicas de uso
3. **APRESENTACAO.md** - Dúvidas técnicas
4. **RESPOSTAS_CONCEITUAIS.md** - Dúvidas conceituais
5. Código fonte - Comentários detalhados em cada módulo

---

## 🚀 Início Rápido

```bash
# Clone o repositório
git clone <url>
cd calc_compiler

# Execute um exemplo
python3 main.py entrada.calc

# Veja o código gerado
cat saida.py

# Execute o código
python3 saida.py
```

---

**Compilador CalcLang 2.0 - Projeto Educacional**
