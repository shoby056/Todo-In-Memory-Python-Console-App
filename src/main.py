"""
Main application entry point for the Todo CLI application.

This module coordinates the application flow by initializing
the storage and CLI interface, then running the main loop.
"""

from storage import TodoStorage
from cli import TodoCLI


def main():
    """
    Main function to run the Todo CLI application.

    This function:
    1. Initializes the storage system
    2. Creates the CLI interface
    3. Starts the main application loop
    """
    # Initialize the storage system
    storage = TodoStorage()

    # Create the CLI interface with the storage
    cli = TodoCLI(storage)

    # Run the main application loop
    cli.run()


if __name__ == "__main__":
    main()