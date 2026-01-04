#!/usr/bin/env python3
"""
Main application entry point for the Todo Console App.
"""

from src.todo_app.cli.menu import Menu

def main():
    """Main function to start the Todo Console App."""
    print("Welcome to the Todo Console App!")
    menu = Menu()
    menu.run()

if __name__ == "__main__":
    main()