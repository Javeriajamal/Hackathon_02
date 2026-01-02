# Phase-1 Todo Application

This directory contains the Phase-1 implementation of a Todo application with CLI interface.

## Features Implemented

### Add Task Feature

The Add Task feature enables users to create new todo items in the in-memory collection via the command-line interface. This foundational feature allows users to input task details (title and optional description) which are then stored with a unique identifier and default incomplete status.

#### Implementation Details

**Files Created:**
1. `src/models/task.py` - Defines the Task data model with validation
2. `src/services/task_service.py` - Implements the TaskService with business logic
3. `src/cli/cli_interface.py` - Provides the command-line interface
4. `src/main.py` - Main entry point for the application

#### Key Features

- **Task Creation**: Users can add tasks with titles
- **Optional Description**: Tasks can include an optional description
- **Input Validation**: Empty or whitespace-only titles are rejected
- **Unique Identifiers**: Each task gets a unique ID
- **Default Status**: New tasks have an "incomplete" status by default
- **CLI Interface**: Simple command-line interface for user interaction

### List Tasks Feature

The List Tasks feature enables users to view all todo items currently stored in memory via the command-line interface. This feature provides a snapshot of all tasks, including their titles, optional descriptions, unique identifiers, and completion status, allowing users to track their progress.

#### Implementation Details

**Files Modified:**
1. `src/services/task_service.py` - Contains the `get_all_tasks` method for retrieving all tasks
2. `src/cli/cli_interface.py` - Contains the `list_tasks` method and CLI command handling

#### Key Features

- **Task Listing**: Users can view all tasks with the `list` command
- **Complete Information Display**: Each task shows its ID, title, description (if available), and completion status
- **Status Indication**: Uses 'O' for incomplete tasks and 'X' for completed tasks
- **Empty List Handling**: Shows "No tasks found." when there are no tasks to display
- **Clean Formatting**: Tasks are displayed in a readable format with clear separation

#### Usage

```bash
# Show help
python src/main.py help

# Add a task with title only
python src/main.py add "My Task"

# Add a task with title and description
python src/main.py add "My Task" "Task description here"

# List all tasks
python src/main.py list
```

#### Validation

The implementation satisfies all requirements from the specification:
- ✅ Users can add tasks with titles via the CLI
- ✅ Tasks are stored in memory with unique identifiers
- ✅ Tasks have default "incomplete" status
- ✅ Optional descriptions can be added to tasks
- ✅ Invalid input is handled with clear error messages
- ✅ All functionality is independently testable and functional
- ✅ Users can view all tasks currently stored in memory
- ✅ System displays unique identifiers for each task
- ✅ System displays the title of each task
- ✅ System displays the description of each task (if it exists)
- ✅ System shows the completion status (complete/incomplete) for each task
- ✅ System displays tasks in a clear, readable format on the command line
- ✅ System shows an appropriate message when no tasks exist in the collection
- ✅ System allows the user to request the task list at any time during the session
- ✅ System presents tasks in a consistent order (by creation order)

### Update Tasks Feature

The Update Tasks feature enables users to modify the details of an existing todo item stored in memory via the command-line interface. Users can change the task's title and/or description while preserving its unique identifier and completion status, allowing for corrections or modifications to task information during the session.

#### Implementation Details

**Files Modified:**
1. `src/services/task_service.py` - Contains the `update_task` method for updating tasks
2. `src/cli/cli_interface.py` - Contains the `update_task` method and CLI command handling

#### Key Features

- **Task Title Update**: Users can update task titles with the `update` command
- **Task Description Update**: Users can update task descriptions with the `update` command
- **Partial Updates**: Users can update just title, just description, or both
- **Identity Preservation**: Task unique identifiers remain unchanged during updates
- **Status Preservation**: Task completion status remains unchanged during updates
- **Validation**: Empty or whitespace-only titles are rejected
- **Error Handling**: Clear error messages for invalid task IDs or invalid input

#### Usage

```bash
# Show help
python src/main.py help

# Add a task first
python src/main.py add "My Task" "Task description here"

# List tasks to get the task ID
python src/main.py list

# Update task title only
python src/main.py update <task_id> "New Title"

# Update task description only (title remains unchanged)
python src/main.py update <task_id> "" "New Description"

# Update both title and description
python src/main.py update <task_id> "New Title" "New Description"
```

#### Validation

The implementation satisfies all requirements from the specification:
- ✅ Users can select an existing task by its unique identifier for updating
- ✅ System allows updating the task title with a non-empty value
- ✅ System allows updating the task description (optional field)
- ✅ System validates that the new title is not empty or whitespace-only
- ✅ System preserves the task's unique identifier during the update
- ✅ System preserves the task's completion status during the update
- ✅ System updates the task in the in-memory collection
- ✅ System displays a confirmation message after successful update
- ✅ System rejects updates with invalid task IDs and shows appropriate error messages
- ✅ System rejects updates with empty titles and shows appropriate error messages

### Delete Tasks Feature

The Delete Tasks feature enables users to permanently remove an existing todo item from the in-memory collection via the command-line interface. Once deleted, the task is no longer visible or accessible during the current session, allowing users to clean up their task list and maintain focus on relevant items.

#### Implementation Details

**Files Modified:**
1. `src/services/task_service.py` - Contains the `delete_task` method for deleting tasks
2. `src/cli/cli_interface.py` - Contains the `delete_task` method and CLI command handling

#### Key Features

- **Task Deletion**: Users can delete tasks by their unique identifier with the `delete` command
- **Task Existence Validation**: System validates that the task exists before attempting deletion
- **Safe Removal**: Tasks are safely removed from the in-memory collection
- **Clear Feedback**: System shows clear success or error messages
- **Other Tasks Preserved**: All other tasks remain unaffected during deletion
- **Error Handling**: Clear error messages for invalid task IDs

#### Usage

```bash
# Show help
python src/main.py help

# Add a task first
python src/main.py add "My Task" "Task description here"

# List tasks to get the task ID
python src/main.py list

# Delete a task by its ID
python src/main.py delete <task_id>
```

#### Validation

The implementation satisfies all requirements from the specification:
- ✅ System allows users to select an existing task by its unique identifier for deletion
- ✅ System removes the selected task from the in-memory collection
- ✅ System validates that the task exists before attempting deletion
- ✅ System displays a confirmation message after successful deletion
- ✅ System handles invalid task IDs gracefully and shows appropriate error messages
- ✅ System preserves all other tasks in the collection during deletion
- ✅ System rejects deletion attempts for non-existent tasks with appropriate feedback

### Complete Tasks Feature

The Complete Tasks feature enables users to toggle the completion status of an existing todo item stored in memory via the command-line interface. This feature allows users to track which tasks are finished and which are still pending, helping them monitor their progress during the session.

#### Implementation Details

**Files Modified:**
1. `src/services/task_service.py` - Contains methods for marking tasks as complete/incomplete and toggling status
2. `src/cli/cli_interface.py` - Contains the methods and CLI command handling for completion status

#### Key Features

- **Mark Complete**: Users can mark tasks as complete with the `complete` command
- **Mark Incomplete**: Users can mark tasks as incomplete with the `incomplete` command
- **Toggle Status**: Users can toggle task status with the `toggle` command
- **Task Existence Validation**: System validates that the task exists before attempting status change
- **Clear Feedback**: System shows clear success or error messages
- **Status Preservation**: All other task properties remain unchanged during status updates
- **Error Handling**: Clear error messages for invalid task IDs

#### Usage

```bash
# Show help
python src/main.py help

# Add a task first
python src/main.py add "My Task" "Task description here"

# List tasks to get the task ID
python src/main.py list

# Mark a task as complete
python src/main.py complete <task_id>

# Mark a task as incomplete
python src/main.py incomplete <task_id>

# Toggle a task's status
python src/main.py toggle <task_id>
```

#### Validation

The implementation satisfies all requirements from the specification:
- ✅ System allows users to select an existing task by its unique identifier for status change
- ✅ System changes the completion status of the selected task from incomplete to complete
- ✅ System changes the completion status of the selected task from complete to incomplete
- ✅ System validates that the task exists before attempting status change
- ✅ System displays a confirmation message after successful status change
- ✅ System handles invalid task IDs gracefully and shows appropriate error messages
- ✅ System updates the task list display to reflect the new status immediately
- ✅ System preserves all other task properties during status change
- ✅ System rejects status change attempts for non-existent tasks with appropriate feedback

### Main CLI Menu Feature

The Main CLI Menu feature provides an interactive menu interface for the Phase-1 in-memory Todo CLI application. This feature replaces command-line argument-based interaction with a user-friendly menu system that allows users to perform all Todo operations through numbered menu options (1-7). The menu persists tasks in memory throughout the entire runtime session and provides clear prompts, success messages, and error handling.

#### Implementation Details

**Files Created:**
1. `phase-1/implementation/main_cli/main_menu.py` - Implements the interactive menu system with numbered options (1-7)
2. `phase-1/implementation/main_cli/demo.py` - Demonstrates the complete functionality of the menu system

#### Key Features

- **Interactive Menu Navigation**: Users can navigate the menu system to easily perform all Todo operations without remembering command syntax
- **Task Persistence**: Tasks persist in memory throughout the entire session so users can perform multiple operations on their tasks during a single runtime
- **Task Operations**: Users can perform all task operations (add, view, update, delete, mark complete/incomplete) through the interactive menu
- **Menu Options**: Clear numbered menu options (1-7) for different operations:
  1. Add Task
  2. View All Tasks
  3. Update Task
  4. Delete Task
  5. Mark Task Complete
  6. Mark Task Incomplete
  7. Exit
- **Input Validation**: System accepts numeric input (1-7) and executes the corresponding feature
- **Error Handling**: Invalid menu selections are handled gracefully with appropriate error messages
- **Clear Prompts**: System shows clear prompts during each operation
- **Success Messages**: Success messages are displayed after successful operations
- **Clean Exit**: Exit option terminates the program cleanly

#### Usage

```bash
# Run the interactive menu system
cd phase-1/implementation/main_cli/
python main_menu.py

# Run the demo script
python demo.py
```

#### Menu Options

1. **Add Task**: Add a new task with title and optional description
2. **View All Tasks**: List all existing tasks with their details
3. **Update Task**: Update an existing task's title and/or description
4. **Delete Task**: Remove an existing task from the list
5. **Mark Task Complete**: Mark a task as complete
6. **Mark Task Incomplete**: Mark a task as incomplete
7. **Exit**: Terminate the application cleanly

#### Validation

The implementation satisfies all requirements from the specification:
- ✅ System displays a numbered main menu after every action with options 1-7
- ✅ System accepts numeric input (1-7) and executes the corresponding feature
- ✅ Option 1 implements Add Task functionality
- ✅ Option 2 implements View All Tasks functionality
- ✅ Option 3 implements Update Task functionality
- ✅ Option 4 implements Delete Task functionality
- ✅ Option 5 implements Mark Task Complete functionality
- ✅ Option 6 implements Mark Task Incomplete functionality
- ✅ Option 7 implements Exit functionality
- ✅ Tasks persist in memory for the entire runtime session
- ✅ System shows clear prompts during each operation
- ✅ System displays success messages after successful operations
- ✅ System displays clear error messages for failed operations
- ✅ System returns to the main menu after each operation completion
- ✅ System terminates the program cleanly when option 7 is selected
- ✅ System handles invalid menu selections gracefully and prompts for valid input
- ✅ System validates user input during task operations and shows appropriate error messages

## Architecture

The implementation follows the specified architecture:
- **Model**: Task class with validation and data structure
- **Service**: TaskService handling business logic and storage
- **CLI**: Command-line interface for user interaction
- **Main**: Entry point coordinating the components