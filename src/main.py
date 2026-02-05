#!/usr/bin/env python3
"""
Todo CLI Application - Main Entry Point

This is the main entry point for the todo command-line application.
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cli.cli_interface import TodoCLI


def main():
    """Main function to start the todo CLI application."""
    print("Welcome to the Todo CLI Application!")
    print("Type 'help' for available commands or 'exit' to quit.")

    cli = TodoCLI()
    try:
        cli.cmdloop()
    except KeyboardInterrupt:
        print("\nExiting application...")
        sys.exit(0)


if __name__ == "__main__":
    main()