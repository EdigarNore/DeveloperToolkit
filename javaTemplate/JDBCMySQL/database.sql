-- Create database
CREATE DATABASE student_management;

-- Select database
USE student_management;

-- Create students table
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    age INT NOT NULL
);

-- Insert sample records
INSERT INTO students (name, age)
VALUES
('Edgar', 21),
('Brian', 23),
('Mary', 20);
