"""
Módulo Parser - Análise Sintática
Responsável por verificar se a sequência de tokens segue a gramática da linguagem
"""

from dataclasses import dataclass
from typing import List, Optional, Union
from lexer import Token, TokenType, Lexer


@dataclass
class ASTNode:
    """Nó base da Árvore Sintática Abstrata (AST)"""
    line: int


@dataclass
class SetNode(ASTNode):
    """Nó para comando SET"""
    variable: str
    value: Union[str, int, float]  # pode ser número ou variável


@dataclass
class OperationNode(ASTNode):
    """Nó para operações aritméticas (ADD, SUB, MUL, DIV)"""
    operation: str  # ADD, SUB, MUL, DIV
    operand1: Union[str, int, float]  # pode ser número ou variável
    operand2: Union[str, int, float]  # pode ser número ou variável


@dataclass
class PrintNode(ASTNode):
    """Nó para comando PRINT"""
    variable: str


class Parser:
    """Analisador Sintático para CalcLang 2.0"""

    def __init__(self, tokens: List[Token]):
        """
        Inicializa o parser

        Args:
            tokens: lista de tokens gerada pelo lexer
        """
        self.tokens = tokens
        self.position = 0
        self.current_token = self.tokens[0] if tokens else None

    def error(self, message: str):
        """Gera erro sintático"""
        if self.current_token:
            raise Exception(f"Erro sintático na linha {self.current_token.line}: {message}")
        else:
            raise Exception(f"Erro sintático: {message}")

    def advance(self):
        """Avança para o próximo token"""
        self.position += 1
        if self.position < len(self.tokens):
            self.current_token = self.tokens[self.position]
        else:
            self.current_token = None

    def peek(self, offset: int = 1) -> Optional[Token]:
        """Visualiza token à frente sem avançar"""
        peek_pos = self.position + offset
        if peek_pos < len(self.tokens):
            return self.tokens[peek_pos]
        return None

    def expect(self, token_type: TokenType) -> Token:
        """
        Verifica se o token atual é do tipo esperado

        Args:
            token_type: tipo de token esperado

        Returns:
            token atual

        Raises:
            Exception: se o token não for do tipo esperado
        """
        if self.current_token is None:
            self.error(f"Esperado {token_type.name}, mas encontrado fim de arquivo")

        if self.current_token.type != token_type:
            self.error(f"Esperado {token_type.name}, mas encontrado {self.current_token.type.name}")

        token = self.current_token
        self.advance()
        return token

    def parse_operand(self) -> Union[str, int, float]:
        """
        Analisa um operando (pode ser número ou identificador)

        Returns:
            valor do operando (string para identificador, int/float para número)
        """
        if self.current_token.type == TokenType.NUMBER:
            value = self.current_token.value
            # Converte para int ou float
            if '.' in value:
                result = float(value)
            else:
                result = int(value)
            self.advance()
            return result

        elif self.current_token.type == TokenType.IDENTIFIER:
            value = self.current_token.value
            self.advance()
            return value

        else:
            self.error(f"Esperado NUMBER ou IDENTIFIER, mas encontrado {self.current_token.type.name}")

    def parse_set_statement(self) -> SetNode:
        """
        Analisa comando SET
        Gramática: SET IDENTIFIER NUMBER
        """
        line = self.current_token.line
        self.expect(TokenType.SET)

        # Verifica se tem identificador
        if self.current_token.type != TokenType.IDENTIFIER:
            self.error("Esperado nome de variável após SET")

        variable = self.current_token.value
        self.advance()

        # Verifica se tem número
        if self.current_token.type != TokenType.NUMBER:
            self.error(f"Esperado número após nome da variável, mas encontrado {self.current_token.type.name}")

        value = self.current_token.value
        # Converte para int ou float
        if '.' in value:
            value = float(value)
        else:
            value = int(value)

        self.advance()

        return SetNode(line=line, variable=variable, value=value)

    def parse_operation_statement(self, operation: str) -> OperationNode:
        """
        Analisa operações aritméticas
        Gramática: (ADD|SUB|MUL|DIV) OPERAND OPERAND
        """
        line = self.current_token.line
        self.advance()  # consome operação (ADD, SUB, MUL, DIV)

        # Primeiro operando
        if self.current_token is None or self.current_token.type == TokenType.EOF:
            self.error(f"Operação {operation} requer dois operandos")

        operand1 = self.parse_operand()

        # Segundo operando
        if self.current_token is None or self.current_token.type == TokenType.EOF:
            self.error(f"Operação {operation} requer dois operandos")

        operand2 = self.parse_operand()

        return OperationNode(line=line, operation=operation, operand1=operand1, operand2=operand2)

    def parse_print_statement(self) -> PrintNode:
        """
        Analisa comando PRINT
        Gramática: PRINT IDENTIFIER
        """
        line = self.current_token.line
        self.expect(TokenType.PRINT)

        # Verifica se tem identificador
        if self.current_token.type != TokenType.IDENTIFIER:
            self.error("PRINT aceita apenas variáveis")

        variable = self.current_token.value
        self.advance()

        return PrintNode(line=line, variable=variable)

    def parse_statement(self) -> Optional[ASTNode]:
        """
        Analisa uma instrução completa

        Returns:
            Nó AST da instrução ou None se EOF
        """
        if self.current_token is None or self.current_token.type == TokenType.EOF:
            return None

        # SET statement
        if self.current_token.type == TokenType.SET:
            return self.parse_set_statement()

        # Operações aritméticas
        elif self.current_token.type == TokenType.ADD:
            return self.parse_operation_statement("ADD")

        elif self.current_token.type == TokenType.SUB:
            return self.parse_operation_statement("SUB")

        elif self.current_token.type == TokenType.MUL:
            return self.parse_operation_statement("MUL")

        elif self.current_token.type == TokenType.DIV:
            return self.parse_operation_statement("DIV")

        # PRINT statement
        elif self.current_token.type == TokenType.PRINT:
            return self.parse_print_statement()

        else:
            self.error(f"Instrução inválida: {self.current_token.value}")

    def parse(self) -> List[ASTNode]:
        """
        Analisa o programa completo

        Returns:
            Lista de nós AST representando o programa
        """
        statements = []

        while self.current_token is not None and self.current_token.type != TokenType.EOF:
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)

        return statements


def test_parser():
    """Função de teste do parser"""
    code = """
SET a 10
SET b 5
ADD a b
PRINT a
    """

    print("=== ANÁLISE LÉXICA ===")
    lexer = Lexer(code)
    tokens = lexer.tokenize()

    for token in tokens:
        if token.type != TokenType.EOF:
            print(token)

    print("\n=== ANÁLISE SINTÁTICA ===")
    parser = Parser(tokens)
    ast = parser.parse()

    for node in ast:
        print(node)


if __name__ == "__main__":
    test_parser()
