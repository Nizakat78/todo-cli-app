"""
CLI interface and command parsing for the todo application.
"""

import argparse
import sys
from typing import NoReturn
from src.services.todo_service import TodoService


class TodoCLI:
    """
    Command Line Interface for the todo application.
    """

    def __init__(self):
        """
        Initialize the CLI with a TodoService instance.
        """
        self.service = TodoService()

    def create_parser(self) -> argparse.ArgumentParser:
        """
        Create and configure the argument parser with all subcommands.

        Returns:
            argparse.ArgumentParser: Configured argument parser
        """
        parser = argparse.ArgumentParser(
            prog='todo_app.py',
            description='Command-Line Todo Application',
            formatter_class=argparse.RawDescriptionHelpFormatter
        )

        # Create subparsers for different commands
        subparsers = parser.add_subparsers(dest='command', help='Available commands')

        # Add command
        add_parser = subparsers.add_parser('add', help='Add a new task')
        add_parser.add_argument('title', type=str, help='Task title')

        # List command
        list_parser = subparsers.add_parser('list', help='List all tasks')
        list_parser.add_argument('--format', choices=['table', 'json'], default='table',
                                help='Output format (default: table)')

        # Alternative name for list
        ls_parser = subparsers.add_parser('ls', help='List all tasks (alias for list)')
        ls_parser.add_argument('--format', choices=['table', 'json'], default='table',
                               help='Output format (default: table)')

        # Complete command
        complete_parser = subparsers.add_parser('complete', help='Mark task as completed')
        complete_parser.add_argument('id', type=int, help='Task ID')

        # Update command
        update_parser = subparsers.add_parser('update', help='Update task title')
        update_parser.add_argument('id', type=int, help='Task ID')
        update_parser.add_argument('new_title', type=str, help='New task title')

        # Delete command
        delete_parser = subparsers.add_parser('delete', help='Delete a task')
        delete_parser.add_argument('id', type=int, help='Task ID')

        # Help command (optional, argparse provides help automatically)
        help_parser = subparsers.add_parser('help', help='Show help information')

        return parser

    def run_command(self, args) -> int:
        """
        Execute the command based on parsed arguments.

        Args:
            args: Parsed command line arguments

        Returns:
            int: Exit code (0 for success, 1 for general error, 2 for usage error)
        """
        try:
            if args.command == 'add':
                return self.handle_add(args.title)
            elif args.command in ['list', 'ls']:
                return self.handle_list(args.format)
            elif args.command == 'complete':
                return self.handle_complete(args.id)
            elif args.command == 'update':
                return self.handle_update(args.id, args.new_title)
            elif args.command == 'delete':
                return self.handle_delete(args.id)
            elif args.command == 'help' or args.command is None:
                return self.handle_help()
            else:
                print(f"Error: Unknown command '{args.command}'. Use 'help' for available commands.", file=sys.stderr)
                return 2  # Usage error
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1  # General error
        except Exception as e:
            print(f"Unexpected error: {e}", file=sys.stderr)
            return 1  # General error

    def handle_add(self, title: str) -> int:
        """
        Handle the add command.

        Args:
            title (str): The title of the task to add

        Returns:
            int: Exit code (0 for success, 1 for error)
        """
        try:
            task = self.service.add_task(title)
            print(f"Task added successfully with ID: {task.id}")
            return 0
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    def handle_list(self, format_type: str) -> int:
        """
        Handle the list command.

        Args:
            format_type (str): Output format ('table' or 'json')

        Returns:
            int: Exit code (0 for success, 1 for error)
        """
        tasks = self.service.list_tasks()

        if not tasks:
            print("No tasks in the list")
            return 0

        if format_type == 'json':
            import json
            tasks_json = [task.to_dict() for task in tasks]
            print(json.dumps(tasks_json, indent=2))
        else:  # table format
            print(f"{'ID':<4} | {'Title':<20} | Status")
            print("-" * 35)
            for task in tasks:
                status = "[x]" if task.completed else "[ ]"
                print(f"{task.id:<4} | {task.title[:17]:<20} | {status}")

        return 0

    def handle_complete(self, task_id: int) -> int:
        """
        Handle the complete command.

        Args:
            task_id (int): The ID of the task to mark as completed

        Returns:
            int: Exit code (0 for success, 1 for error)
        """
        try:
            self.service.complete_task(task_id)
            print(f"Task {task_id} marked as completed")
            return 0
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    def handle_update(self, task_id: int, new_title: str) -> int:
        """
        Handle the update command.

        Args:
            task_id (int): The ID of the task to update
            new_title (str): The new title for the task

        Returns:
            int: Exit code (0 for success, 1 for error)
        """
        try:
            self.service.update_task(task_id, new_title)
            print(f"Task {task_id} updated successfully")
            return 0
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    def handle_delete(self, task_id: int) -> int:
        """
        Handle the delete command.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            int: Exit code (0 for success, 1 for error)
        """
        try:
            self.service.delete_task(task_id)
            print(f"Task {task_id} deleted successfully")
            return 0
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    def handle_help(self) -> int:
        """
        Handle the help command by showing usage information.

        Returns:
            int: Exit code (0 for success)
        """
        # The argument parser's help will be shown automatically
        # This method exists to maintain consistency in the command structure
        return 0

    def run(self) -> NoReturn:
        """
        Main entry point for the CLI. Parse arguments and execute the appropriate command.
        """
        parser = self.create_parser()
        args = parser.parse_args()

        # If no command is provided, show help
        if args.command is None:
            parser.print_help()
            sys.exit(0)

        exit_code = self.run_command(args)
        sys.exit(exit_code)