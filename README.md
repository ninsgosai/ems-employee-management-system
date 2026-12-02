# EMS Employee Management System

A small command-line system for keeping an employee directory in memory. Each employee is stored in a dictionary keyed by employee ID.

## Overview

The program starts with three employees and opens a menu. From the menu you can add an employee, print the full directory, search by ID, or exit. Records stay in memory for the current run and are not written to a database.

## Features

- Unique employee IDs
- Required name and department text
- Integer age and salary checks
- A table of every employee
- Search by ID, including a missing-ID message

## Technology stack

- Python 3

## Directory structure

```text
employee_management.py
```

## Run

```bash
python employee_management.py
```

The menu options are `1` add, `2` view, `3` search, and `4` exit. Invalid menu choices print an error and return to the menu.

The starting records are employee 101 Satya (HR), 102 Aman (Engineering), and 103 Priya (Finance).
