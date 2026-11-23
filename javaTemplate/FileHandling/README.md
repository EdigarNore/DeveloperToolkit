# Java File Handling

A beginner-friendly Java project demonstrating how to create, write, read, and append information to text files.

## Project Structure

```text
FileHandling/
├── Main.java
├── FileWriterExample.java
├── FileReaderExample.java
├── FileAppendExample.java
└── README.md
```

## Concepts Demonstrated

- **FileWriter:** Writing information into files.
- **FileReader:** Reading information from files.
- **BufferedReader:** Reading text line by line.
- **Appending:** Adding information without deleting existing content.
- **IOException:** Handling file-related errors.

## How to Use

1. Open the project in Eclipse or another Java IDE.
2. Compile all Java files.
3. Run `Main.java`.
4. The program creates `notes.txt`, writes information, reads it, and appends additional content.

## Important Notes

- FileWriter overwrites existing content by default.
- FileWriter with the second argument set to `true` appends content.
- The program needs permission to create and modify files in its working directory.

## Purpose

This template provides reusable examples of Java file handling for beginner and intermediate projects.
