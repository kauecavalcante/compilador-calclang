"""
Módulo Semantic - Análise Semântica
Responsável por verificar o significado do programa e manter a tabela de símbolos
"""

from typing import Dict, List, Union, Optional
from parser import ASTNode, SetNode, OperationNode, PrintNode
from lexer import Lexer


class Symbol:
    """Representa um símbolo na tabela de símbolos"""

    def __init__(self, name: str, value: Union[int, float], line_declared: int):
        """
        Inicializa um símbolo

        Args:
            name: nome da variável
            value: valor da variável
            line_declared: linha onde foi declarada
        """
        self.name = name
        self.value = value
        self.line_declared = line_declared
        self.type = type(value).__name__  # 'int' ou 'float'

    def __repr__(self):
        return f"Symbol(name='{self.name}', value={self.value}, type={self.type}, line={self.line_declared})"


class SymbolTable:
    """Tabela de Símbolos - armazena variáveis declaradas"""

    # Palavras reservadas que não podem ser usadas como identificadores
    RESERVED_WORDS = {'SET', 'ADD', 'SUB', 'MUL', 'DIV', 'PRINT'}

    def __init__(self):
        """Inicializa tabela de símbolos vazia"""
        self.symbols: Dict[str, Symbol] = {}

    def declare(self, name: str, value: Union[int, float], line: int):
        """
        Declara uma nova variável

        Args:
            name: nome da variável
            value: valor inicial
            line: linha da declaração

        Raises:
            Exception: se o nome for palavra reservada ou já declarado
        """
        # Verifica se é palavra reservada
        if name.upper() in self.RESERVED_WORDS:
            raise Exception(f"Erro semântico na linha {line}: '{name}' é palavra reservada e não pode ser usada como variável")

        # Verifica se já foi declarada (opcional - podemos permitir redeclaração)
        if name in self.symbols:
            # Permite redeclaração - atualiza o valor
            self.symbols[name].value = value
            self.symbols[name].line_declared = line
        else:
            # Nova declaração
            self.symbols[name] = Symbol(name, value, line)

    def lookup(self, name: str) -> Optional[Symbol]:
        """
        Busca uma variável na tabela

        Args:
            name: nome da variável

        Returns:
            Symbol se encontrado, None caso contrário
        """
        return self.symbols.get(name)

    def exists(self, name: str) -> bool:
        """
        Verifica se uma variável existe na tabela

        Args:
            name: nome da variável

        Returns:
            True se existe, False caso contrário
        """
        return name in self.symbols

    def get_value(self, name: str) -> Union[int, float]:
        """
        Obtém o valor de uma variável

        Args:
            name: nome da variável

        Returns:
            valor da variável

        Raises:
            Exception: se a variável não existe
        """
        if name not in self.symbols:
            raise Exception(f"Variável '{name}' não declarada")
        return self.symbols[name].value

    def __repr__(self):
        return f"SymbolTable({len(self.symbols)} símbolos)"

    def print_table(self):
        """Imprime a tabela de símbolos de forma legível"""
        print("\n=== TABELA DE SÍMBOLOS ===")
        print(f"{'Nome':<15} {'Valor':<10} {'Tipo':<10} {'Linha':<10}")
        print("-" * 50)
        for symbol in self.symbols.values():
            print(f"{symbol.name:<15} {symbol.value:<10} {symbol.type:<10} {symbol.line_declared:<10}")
        print()


class SemanticAnalyzer:
    """Analisador Semântico para CalcLang 2.0"""

    def __init__(self, ast: List[ASTNode]):
        """
        Inicializa o analisador semântico

        Args:
            ast: árvore sintática abstrata gerada pelo parser
        """
        self.ast = ast
        self.symbol_table = SymbolTable()
        self.errors = []

    def error(self, message: str):
        """Registra um erro semântico"""
        self.errors.append(message)

    def check_variable_declared(self, name: str, line: int) -> bool:
        """
        Verifica se uma variável foi declarada

        Args:
            name: nome da variável
            line: linha onde está sendo usada

        Returns:
            True se declarada, False caso contrário
        """
        if not self.symbol_table.exists(name):
            self.error(f"Erro semântico na linha {line}: variável '{name}' não declarada")
            return False
        return True

    def analyze_set_node(self, node: SetNode):
        """
        Analisa nó SET

        Args:
            node: nó SET da AST
        """
        # Declara a variável na tabela de símbolos
        try:
            self.symbol_table.declare(node.variable, node.value, node.line)
        except Exception as e:
            self.error(str(e))

    def analyze_operation_node(self, node: OperationNode):
        """
        Analisa nó de operação aritmética

        Args:
            node: nó de operação da AST
        """
        # Verifica operando 1
        if isinstance(node.operand1, str):
            self.check_variable_declared(node.operand1, node.line)

        # Verifica operando 2
        if isinstance(node.operand2, str):
            self.check_variable_declared(node.operand2, node.line)

        # Verificação especial para divisão por zero (opcional - em tempo de compilação)
        if node.operation == "DIV":
            if isinstance(node.operand2, (int, float)) and node.operand2 == 0:
                self.error(f"Erro semântico na linha {node.line}: divisão por zero")

    def analyze_print_node(self, node: PrintNode):
        """
        Analisa nó PRINT

        Args:
            node: nó PRINT da AST
        """
        # Verifica se a variável foi declarada
        self.check_variable_declared(node.variable, node.line)

    def analyze(self) -> bool:
        """
        Realiza análise semântica completa

        Returns:
            True se não houver erros, False caso contrário
        """
        # Analisa cada nó da AST
        for node in self.ast:
            if isinstance(node, SetNode):
                self.analyze_set_node(node)

            elif isinstance(node, OperationNode):
                self.analyze_operation_node(node)

            elif isinstance(node, PrintNode):
                self.analyze_print_node(node)

        # Retorna True se não houver erros
        return len(self.errors) == 0

    def print_errors(self):
        """Imprime todos os erros semânticos encontrados"""
        if self.errors:
            print("\n=== ERROS SEMÂNTICOS ===")
            for error in self.errors:
                print(error)
        else:
            print("\n=== ANÁLISE SEMÂNTICA CONCLUÍDA SEM ERROS ===")


def test_semantic():
    """Função de teste do analisador semântico"""

    # Teste 1: Código válido
    print("=" * 60)
    print("TESTE 1: Código válido")
    print("=" * 60)

    code1 = """
SET a 10
SET b 5
ADD a b
PRINT a
    """

    from parser import Parser
    lexer = Lexer(code1)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    ast = parser.parse()

    analyzer = SemanticAnalyzer(ast)
    success = analyzer.analyze()

    analyzer.symbol_table.print_table()
    analyzer.print_errors()

    # Teste 2: Código com erro - variável não declarada
    print("\n" + "=" * 60)
    print("TESTE 2: Variável não declarada")
    print("=" * 60)

    code2 = """
ADD a 10
PRINT a
    """

    lexer = Lexer(code2)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    ast = parser.parse()

    analyzer = SemanticAnalyzer(ast)
    success = analyzer.analyze()

    analyzer.symbol_table.print_table()
    analyzer.print_errors()

    # Teste 3: Uso de palavra reservada como variável
    print("\n" + "=" * 60)
    print("TESTE 3: Palavra reservada como variável")
    print("=" * 60)

    code3 = """
SET ADD 10
    """

    try:
        lexer = Lexer(code3)
        tokens = lexer.tokenize()
        parser = Parser(tokens)
        ast = parser.parse()

        analyzer = SemanticAnalyzer(ast)
        success = analyzer.analyze()

        analyzer.symbol_table.print_table()
        analyzer.print_errors()
    except Exception as e:
        print(f"Erro capturado: {e}")


if __name__ == "__main__":
    test_semantic()
