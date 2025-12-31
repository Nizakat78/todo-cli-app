#!/usr/bin/env python3
"""
Main application entry point for the Command-Line Todo Application.
"""

from src.cli.main import TodoCLI


def main():
    """
    Main function to run the todo application.
    """
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()