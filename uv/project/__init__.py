from .wc_argparse import main as main_argparse
from .wc_argparse import main as main_typer

try:
    import typer
    main = main_typer
    print('Using Typer for command-line interface.')
except ImportError:
    main = main_argparse
    print('Typer not found, falling back to argparse for command-line interface.')
