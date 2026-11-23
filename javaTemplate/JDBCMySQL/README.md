
# Java JDBC MySQL Template

A reusable Java template demonstrating how to connect a Java application to a MySQL database using JDBC.

## Features

- JDBC database connections
- PreparedStatement for SQL queries
- ResultSet for retrieving records
- Create, Read, Update and Delete (CRUD) operations
- Database error handling
- Environment variables for database credentials
- Maven dependency management

## Requirements

- Java 17 or later
- MySQL Server
- Maven
- MySQL Connector/J

## Database Setup

1. Open MySQL Workbench or your MySQL command line.
2. Run the SQL statements in `database.sql`.
3. This creates a database named `student_management` and a `students` table.

## Database Configuration

The application reads database credentials from environment variables.

Configure these variables in your operating system or IDE run configuration:

```env
DB_URL=jdbc:mysql://localhost:3306/student_management
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
```

Replace the example values with your actual MySQL credentials.

**Important:** Never commit real database passwords or credentials to GitHub.

## Project Structure

- `DatabaseConnection.java` — Establishes database connections.
- `DatabaseConnectionTest.java` — Tests the database connection.
- `StudentDAO.java` — Inserts student records.
- `StudentReader.java` — Retrieves student records.
- `StudentUpdater.java` — Updates student records.
- `StudentDeleter.java` — Deletes student records.
- `database.sql` — Creates the database and sample records.
- `pom.xml` — Manages project configuration and dependencies.

## Running the Project

1. Configure your database environment variables.
2. Make sure MySQL Server is running.
3. Open the project in a Maven-compatible Java IDE.
4. Allow Maven to download the project dependencies.
5. Run `DatabaseConnectionTest.java` to test the connection.

## Learning Objectives

This template helps developers understand how Java applications communicate with relational databases using JDBC.
