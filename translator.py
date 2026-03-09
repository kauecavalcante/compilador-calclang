"""
Módulo Translator - Geração de Código Python
Responsável por traduzir a AST para código Python equivalente
"""

from typing import List, Union
from parser import ASTNode, SetNode, OperationNode, PrintNode
from semantic import SymbolTable


class PythonTranslator:
    """Tradutor de CalcLang 2.0 para Python"""

    def __init__(self, ast: List[ASTNode], symbol_table: SymbolTable):
        """
        Inicializa o tradutor

        Args:
            ast: árvore sintática abstrata
            symbol_table: tabela de símbolos (para verificação)
        """
        self.ast = ast
        self.symbol_table = symbol_table
        self.python_code = []

    def get_operand_str(self, operand: Union[str, int, float]) -> str:
        """
        Converte operando para string Python

        Args:
            operand: operando (variável ou número)

        Returns:
            string representando o operando em Python
        """
        if isinstance(operand, str):
            return operand
        else:
            return str(operand)

    def translate_set_node(self, node: SetNode) -> str:
        """
        Traduz nó SET para Python

        Args:
            node: nó SET

        Returns:
            código Python equivalente
        """
        return f"{node.variable} = {node.value}"

    def translate_operation_node(self, node: OperationNode) -> str:
        """
        Traduz nó de operação para Python

        Args:
            node: nó de operação

        Returns:
            código Python equivalente
        """
        operand1_str = self.get_operand_str(node.operand1)
        operand2_str = self.get_operand_str(node.operand2)

        # Mapeia operações para operadores Python
        operations_map = {
            'ADD': '+',
            'SUB': '-',
            'MUL': '*',
            'DIV': '/'
        }

        operator = operations_map.get(node.operation, '+')

        # Gera expressão Python
        return f"print({operand1_str} {operator} {operand2_str})"

    def translate_print_node(self, node: PrintNode) -> str:
        """
        Traduz nó PRINT para Python

        Args:
            node: nó PRINT

        Returns:
            código Python equivalente
        """
        return f"print({node.variable})"

    def translate(self) -> str:
        """
        Traduz toda a AST para código Python

        Returns:
            código Python completo
        """
        # Adiciona cabeçalho
        self.python_code.append("# Código gerado pelo compilador CalcLang 2.0")
        self.python_code.append("# Tradução automática para Python\n")

        # Traduz cada nó
        for node in self.ast:
            if isinstance(node, SetNode):
                code = self.translate_set_node(node)
                self.python_code.append(code)

            elif isinstance(node, OperationNode):
                code = self.translate_operation_node(node)
                self.python_code.append(code)

            elif isinstance(node, PrintNode):
                code = self.translate_print_node(node)
                self.python_code.append(code)

        return '\n'.join(self.python_code)

    def save_to_file(self, filename: str):
        """
        Salva código Python em arquivo

        Args:
            filename: nome do arquivo de saída
        """
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(self.translate())


def test_translator():
    """Função de teste do tradutor"""
    from lexer import Lexer
    from parser import Parser
    from semantic import SemanticAnalyzer

    code = """
SET a 10
SET b 5
ADD a b
SUB a 3
MUL b 2
DIV a b
PRINT a
PRINT b
    """

    print("=== CÓDIGO FONTE CalcLang ===")
    print(code)

    # Análise Léxica
    lexer = Lexer(code)
    tokens = lexer.tokenize()

    # Análise Sintática
    parser = Parser(tokens)
    ast = parser.parse()

    # Análise Semântica
    analyzer = SemanticAnalyzer(ast)
    if not analyzer.analyze():
        print("\n=== ERROS SEMÂNTICOS ENCONTRADOS ===")
        analyzer.print_errors()
        return

    # Geração de Código
    translator = PythonTranslator(ast, analyzer.symbol_table)
    python_code = translator.translate()

    print("\n=== CÓDIGO PYTHON GERADO ===")
    print(python_code)


if __name__ == "__main__":
    test_translator()
