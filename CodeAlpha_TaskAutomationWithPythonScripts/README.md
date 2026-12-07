# CodeAlpha Task Automation with Python

A simple Python-based file automation script developed as part of the CodeAlpha Python Programming Internship.

## Project Description

This project automatically identifies all `.jpg` image files in a source folder and moves them into a separate destination folder.

It reduces the need to manually search for and organize image files.

## Features

- Automatically creates source and destination folders if they don't exist.
- Identifies `.jpg` files in the source folder.
- Supports both lowercase `.jpg` and uppercase `.JPG` extensions.
- Moves matching files using Python's `shutil` module.
- Displays the names of moved files.
- Counts the total number of files moved.
- Handles cases where no JPG files are found.

## Technologies Used

- Python 3
- `os` module
- `shutil` module
- File handling
- Loops and conditional statements

## Project Structure

```text
CodeAlpha_TaskAutomationWithPythonScripts/
│
├── images/
├── JPG_Files/
├── main3.py
└── README.md
```

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Run the following command:

```bash
python main3.py
```

4. Place `.jpg` image files inside the `images` folder.
5. Run the script.
6. The matching files will automatically move into the `JPG_Files` folder.

## Sample Output

```text
Moved: photo1.jpg
Moved: photo2.jpg

Successfully moved 2 JPG file(s)!
```

If no JPG files are found:

```text
No JPG files found.
```

## Internship

Developed as part of the **CodeAlpha Python Programming Internship – December 2026**.