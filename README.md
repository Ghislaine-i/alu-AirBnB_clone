# AirBnB Clone - The Console

## Project Description

This is the first step towards building a full web application: the AirBnB clone. This initial phase focuses on creating a command interpreter to manage AirBnB objects. The console will serve as the foundation for subsequent projects including HTML/CSS templating, database storage, API, and front-end integration.

The command interpreter allows users to create, retrieve, update, and destroy objects while managing the serialization and deserialization of instances to and from JSON files.

## Command Interpreter

The command interpreter is a shell-like interface that allows you to manage AirBnB objects through commands. It provides a way to create new objects, retrieve objects from storage, perform operations on objects, update attributes, and destroy objects.

### How to Start It

To start the command interpreter, navigate to the project directory and run:

```bash
./console.py
```

Or alternatively:

```bash
python3 console.py
```

You should see the prompt `(hbnb)` indicating the console is ready to accept commands.

### How to Use It

The console works in two modes:

**Interactive Mode:**
```bash
$ ./console.py
(hbnb) help

Documented commands (type help <topic>):
========================================
EOF  help  quit

(hbnb) 
(hbnb) quit
$
```

**Non-Interactive Mode:**
```bash
$ echo "help" | ./console.py
(hbnb)

Documented commands (type help <topic>):
========================================
EOF  help  quit
(hbnb) 
$
```

### Available Commands

* `quit` - Exit the program
* `EOF` - Exit the program (Ctrl+D)
* `help` - Display help information
* `help <command>` - Display help for a specific command
* `create <class>` - Create a new instance of a class
* `show <class> <id>` - Display the string representation of an instance
* `destroy <class> <id>` - Delete an instance
* `all` or `all <class>` - Display all instances or all instances of a class
* `update <class> <id> <attribute> <value>` - Update an instance attribute

### Examples

**Starting the console:**
```bash
$ ./console.py
(hbnb)
```

**Creating a new User:**
```bash
(hbnb) create User
49faff9a-6318-451f-87b6-910505c55907
```

**Showing an object:**
```bash
(hbnb) show User 49faff9a-6318-451f-87b6-910505c55907
[User] (49faff9a-6318-451f-87b6-910505c55907) {'id': '49faff9a-6318-451f-87b6-910505c55907', 'created_at': datetime.datetime(2024, 1, 21, 10, 30, 0), 'updated_at': datetime.datetime(2024, 1, 21, 10, 30, 0)}
```

**Updating an object:**
```bash
(hbnb) update User 49faff9a-6318-451f-87b6-910505c55907 first_name "Betty"
(hbnb) show User 49faff9a-6318-451f-87b6-910505c55907
[User] (49faff9a-6318-451f-87b6-910505c55907) {'id': '49faff9a-6318-451f-87b6-910505c55907', 'created_at': datetime.datetime(2024, 1, 21, 10, 30, 0), 'updated_at': datetime.datetime(2024, 1, 21, 10, 35, 0), 'first_name': 'Betty'}
```

**Displaying all objects:**
```bash
(hbnb) all
["[User] (49faff9a-6318-451f-87b6-910505c55907) {'id': '49faff9a-6318-451f-87b6-910505c55907', 'created_at': datetime.datetime(2024, 1, 21, 10, 30, 0), 'updated_at': datetime.datetime(2024, 1, 21, 10, 35, 0), 'first_name': 'Betty'}"]
```

**Destroying an object:**
```bash
(hbnb) destroy User 49faff9a-6318-451f-87b6-910505c55907
(hbnb) show User 49faff9a-6318-451f-87b6-910505c55907
** no instance found **
```

**Exiting the console:**
```bash
(hbnb) quit
$
```

## Project Structure

```
alu-AirBnB_clone/
├── console.py          # Command interpreter
├── models/            # Model classes
│   ├── __init__.py
│   ├── base_model.py
│   ├── user.py
│   └── engine/
│       ├── __init__.py
│       └── file_storage.py
├── tests/             # Unit tests
├── README.md
└── AUTHORS
```

## Testing

To run the tests, use:

```bash
python3 -m unittest discover tests
```

For specific test files:

```bash
python3 -m unittest tests/test_models/test_base_model.py
```

## Authors

See the AUTHORS file for a complete list of contributors to this project.