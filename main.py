#!/usr/bin/env python3
"""
Compilador CalcLang 2.0
Sistema completo de compilação com análise léxica, sintática, semântica e geração de código

Autor: Desenvolvido para atividade acadêmica
Data: 2026
"""

import sys
import os
from typing import Optional

from lexer import Lexer, TokenType
from parser import Parser
from semantic import SemanticAnalyzer
from translator import PythonTranslator


class CalcLangCompiler:
    """Compilador completo para CalcLang 2.0"""

    def __init__(self, source_file: str, output_file: str = "saida.py", verbose: bool = True):
        """
        Inicializa o compilador

        Args:
            source_file: arquivo fonte .calc
            output_file: arquivo de saída .py
            verbose: se True, exibe informações detalhadas do processo
        """
        self.source_file = source_file
        self.output_file = output_file
        self.verbose = verbose

        self.source_code = ""
        self.tokens = []
        self.ast = []
        self.analyzer = None
        self.translator = None

    def read_source(self) -> bool:
        """
        Lê o arquivo fonte

        Returns:
            True se sucesso, False caso contrário
        """
        try:
            with open(self.source_file, 'r', encoding='utf-8') as f:
                self.source_code = f.read()

            if self.verbose:
                print(f"\n{'='*60}")
                print(f"ARQUIVO FONTE: {self.source_file}")
                print(f"{'='*60}")
                print(self.source_code)

            return True

        except FileNotFoundError:
            print(f"ERRO: Arquivo '{self.source_file}' não encontrado")
            return False
        except Exception as e:
            print(f"ERRO ao ler arquivo: {e}")
            return False

    def lexical_analysis(self) -> bool:
        """
        Realiza análise léxica

        Returns:
            True se sucesso, False caso contrário
        """
        try:
            if self.verbose:
                print(f"\n{'='*60}")
                print("FASE 1: ANÁLISE LÉXICA")
                print(f"{'='*60}")

            lexer = Lexer(self.source_code)
            self.tokens = lexer.tokenize()

            if self.verbose:
                print(f"\nTokens reconhecidos: {len(self.tokens) - 1}")  # -1 para não contar EOF
                print("\nLista de Tokens:")
                for token in self.tokens:
                    if token.type != TokenType.EOF:
                        print(f"  {token}")

            return True

        except Exception as e:
            print(f"\nERRO LÉXICO: {e}")
            return False

    def syntactic_analysis(self) -> bool:
        """
        Realiza análise sintática

        Returns:
            True se sucesso, False caso contrário
        """
        try:
            if self.verbose:
                print(f"\n{'='*60}")
                print("FASE 2: ANÁLISE SINTÁTICA")
                print(f"{'='*60}")

            parser = Parser(self.tokens)
            self.ast = parser.parse()

            if self.verbose:
                print(f"\nInstruções reconhecidas: {len(self.ast)}")
                print("\nÁrvore Sintática Abstrata (AST):")
                for i, node in enumerate(self.ast, 1):
                    print(f"  {i}. {node}")

            return True

        except Exception as e:
            print(f"\nERRO SINTÁTICO: {e}")
            return False

    def semantic_analysis(self) -> bool:
        """
        Realiza análise semântica

        Returns:
            True se sucesso, False caso contrário
        """
        try:
            if self.verbose:
                print(f"\n{'='*60}")
                print("FASE 3: ANÁLISE SEMÂNTICA")
                print(f"{'='*60}")

            self.analyzer = SemanticAnalyzer(self.ast)
            success = self.analyzer.analyze()

            if self.verbose:
                self.analyzer.symbol_table.print_table()

            if not success:
                print("\n⚠️  ERROS SEMÂNTICOS ENCONTRADOS:")
                for error in self.analyzer.errors:
                    print(f"  • {error}")
                return False

            if self.verbose:
                print("✓ Análise semântica concluída sem erros")

            return True

        except Exception as e:
            print(f"\nERRO SEMÂNTICO: {e}")
            return False

    def code_generation(self) -> bool:
        """
        Gera código Python

        Returns:
            True se sucesso, False caso contrário
        """
        try:
            if self.verbose:
                print(f"\n{'='*60}")
                print("FASE 4: GERAÇÃO DE CÓDIGO PYTHON")
                print(f"{'='*60}")

            self.translator = PythonTranslator(self.ast, self.analyzer.symbol_table)
            python_code = self.translator.translate()

            # Salva em arquivo
            with open(self.output_file, 'w', encoding='utf-8') as f:
                f.write(python_code)

            if self.verbose:
                print(f"\nCódigo Python gerado:")
                print("-" * 60)
                print(python_code)
                print("-" * 60)
                print(f"\n✓ Código salvo em: {self.output_file}")

            return True

        except Exception as e:
            print(f"\nERRO na geração de código: {e}")
            return False

    def compile(self) -> bool:
        """
        Executa todas as fases da compilação

        Returns:
            True se sucesso, False caso contrário
        """
        print("\n" + "="*60)
        print(" COMPILADOR CalcLang 2.0")
        print("="*60)

        # Fase 0: Leitura do arquivo
        if not self.read_source():
            return False

        # Fase 1: Análise Léxica
        if not self.lexical_analysis():
            return False

        # Fase 2: Análise Sintática
        if not self.syntactic_analysis():
            return False

        # Fase 3: Análise Semântica
        if not self.semantic_analysis():
            return False

        # Fase 4: Geração de Código
        if not self.code_generation():
            return False

        print(f"\n{'='*60}")
        print("✓ COMPILAÇÃO CONCLUÍDA COM SUCESSO!")
        print(f"{'='*60}\n")

        return True


def print_usage():
    """Imprime instruções de uso"""
    print("""
Uso: python main.py <arquivo_entrada.calc> [arquivo_saida.py]

Argumentos:
  arquivo_entrada.calc    Arquivo fonte em CalcLang 2.0 (obrigatório)
  arquivo_saida.py        Arquivo de saída Python (opcional, padrão: saida.py)

Exemplos:
  python main.py entrada.calc
  python main.py entrada.calc saida.py
  python main.py exemplos/teste1.calc output/resultado.py

Opções:
  -h, --help              Exibe esta mensagem de ajuda
  -q, --quiet             Modo silencioso (apenas erros)
    """)


def main():
    """Função principal"""

    # Verifica argumentos
    if len(sys.argv) < 2:
        print("ERRO: Nenhum arquivo de entrada fornecido")
        print_usage()
        sys.exit(1)

    # Help
    if sys.argv[1] in ['-h', '--help']:
        print_usage()
        sys.exit(0)

    # Modo silencioso
    verbose = True
    args = sys.argv[1:]

    if '-q' in args or '--quiet' in args:
        verbose = False
        args = [arg for arg in args if arg not in ['-q', '--quiet']]

    # Arquivo de entrada
    source_file = args[0]

    # Arquivo de saída (opcional)
    if len(args) > 1:
        output_file = args[1]
    else:
        output_file = "saida.py"

    # Compila
    compiler = CalcLangCompiler(source_file, output_file, verbose)
    success = compiler.compile()

    # Retorna código de saída
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
