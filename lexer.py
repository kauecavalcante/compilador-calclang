"""
Módulo Lexer - Análise Léxica
Responsável por transformar o código fonte em tokens
"""

from enum import Enum
from dataclasses import dataclass
from typing import List, Optional


class TokenType(Enum):
    """Tipos de tokens reconhecidos pela linguagem CalcLang 2.0"""
    # Palavras reservadas
    SET = "SET"
    ADD = "ADD"
    SUB = "SUB"
    MUL = "MUL"
    DIV = "DIV"
    PRINT = "PRINT"

    # Identificadores e literais
    IDENTIFIER = "IDENTIFIER"
    NUMBER = "NUMBER"

    # Fim de linha
    EOF = "EOF"


@dataclass
class Token:
    """Representa um token da linguagem"""
    type: TokenType
    value: str
    line: int
    column: int

    def __repr__(self):
        return f"Token({self.type.name}, '{self.value}', linha={self.line}, col={self.column})"


class Lexer:
    """Analisador Léxico para CalcLang 2.0"""

    # Palavras reservadas da linguagem
    KEYWORDS = {
        'SET', 'ADD', 'SUB', 'MUL', 'DIV', 'PRINT'
    }

    def __init__(self, source_code: str):
        """
        Inicializa o lexer

        Args:
            source_code: código fonte a ser analisado
        """
        self.source = source_code
        self.position = 0
        self.line = 1
        self.column = 1
        self.current_char = self.source[0] if source_code else None

    def error(self, message: str):
        """Gera erro léxico"""
        raise Exception(f"Erro léxico na linha {self.line}, coluna {self.column}: {message}")

    def advance(self):
        """Avança para o próximo caractere"""
        if self.current_char == '\n':
            self.line += 1
            self.column = 1
        else:
            self.column += 1

        self.position += 1
        if self.position >= len(self.source):
            self.current_char = None
        else:
            self.current_char = self.source[self.position]

    def peek(self, offset: int = 1) -> Optional[str]:
        """Visualiza caractere à frente sem avançar"""
        peek_pos = self.position + offset
        if peek_pos >= len(self.source):
            return None
        return self.source[peek_pos]

    def skip_whitespace(self):
        """Pula espaços em branco (exceto quebras de linha)"""
        while self.current_char is not None and self.current_char in ' \t\r':
            self.advance()

    def skip_comment(self):
        """Pula comentários (linhas começando com #)"""
        if self.current_char == '#':
            while self.current_char is not None and self.current_char != '\n':
                self.advance()

    def read_number(self) -> Token:
        """Lê um número inteiro ou decimal"""
        start_line = self.line
        start_col = self.column
        result = ''

        while self.current_char is not None and (self.current_char.isdigit() or self.current_char == '.'):
            result += self.current_char
            self.advance()

        # Validação básica de número
        if result.count('.') > 1:
            self.error(f"Número inválido: {result}")

        return Token(TokenType.NUMBER, result, start_line, start_col)

    def read_identifier(self) -> Token:
        """Lê um identificador ou palavra reservada"""
        start_line = self.line
        start_col = self.column
        result = ''

        # Identificador deve começar com letra
        while self.current_char is not None and (self.current_char.isalpha() or self.current_char == '_'):
            result += self.current_char
            self.advance()

        # Verifica se é número após letra (inválido)
        if self.current_char is not None and self.current_char.isdigit():
            self.error(f"Identificador inválido: {result}{self.current_char}. Identificadores devem conter apenas letras.")

        # Verifica se é palavra reservada
        if result.upper() in self.KEYWORDS:
            token_type = TokenType[result.upper()]
        else:
            token_type = TokenType.IDENTIFIER

        return Token(token_type, result, start_line, start_col)

    def get_next_token(self) -> Token:
        """Obtém o próximo token do código fonte"""
        while self.current_char is not None:
            # Pula espaços em branco
            if self.current_char in ' \t\r':
                self.skip_whitespace()
                continue

            # Pula comentários
            if self.current_char == '#':
                self.skip_comment()
                continue

            # Quebra de linha
            if self.current_char == '\n':
                self.advance()
                continue

            # Números
            if self.current_char.isdigit():
                return self.read_number()

            # Identificadores e palavras reservadas
            if self.current_char.isalpha() or self.current_char == '_':
                return self.read_identifier()

            # Caractere desconhecido
            self.error(f"Caractere desconhecido: '{self.current_char}'")

        # Fim do arquivo
        return Token(TokenType.EOF, '', self.line, self.column)

    def tokenize(self) -> List[Token]:
        """
        Tokeniza todo o código fonte

        Returns:
            Lista de tokens
        """
        tokens = []

        while True:
            token = self.get_next_token()
            tokens.append(token)

            if token.type == TokenType.EOF:
                break

        return tokens


def test_lexer():
    """Função de teste do lexer"""
    code = """
SET a 10
SET b 5
ADD a b
PRINT a
    """

    lexer = Lexer(code)
    tokens = lexer.tokenize()

    print("=== ANÁLISE LÉXICA ===")
    for token in tokens:
        if token.type != TokenType.EOF:
            print(token)


if __name__ == "__main__":
    test_lexer()
