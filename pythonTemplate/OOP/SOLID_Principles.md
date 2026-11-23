# SOLID Principles in Python

SOLID is a collection of five software design principles
that help developers write maintainable, flexible and
reusable object-oriented code.

## 1. Single Responsibility Principle (SRP)

A class should have one main responsibility and one
primary reason to change.

Example: A Student class handles student information,
while a StudentReport class generates reports.

File: single_responsibility.py

## 2. Open-Closed Principle (OCP)

Software entities should be open for extension but
closed for modification.

Example: New shapes can be added without changing
the existing area calculation function.

File: open_closed_principle.py

## 3. Liskov Substitution Principle (LSP)

Objects of a child class should be usable wherever
objects of the parent class are expected without
breaking expected behaviour.

File: liskov_substitution.py

## 4. Interface Segregation Principle (ISP)

Classes should not be forced to implement methods
they do not need.

Example: Programming and design responsibilities
can use separate interfaces.

File: interface_segregation.py

## 5. Dependency Inversion Principle (DIP)

High-level modules should depend on abstractions
rather than concrete implementations.

Example: A User class can work with different
notification services through a shared interface.

File: dependency_inversion.py

## Why SOLID Matters

SOLID principles help developers:

- Reduce tightly coupled code.
- Improve code organization.
- Make software easier to maintain.
- Reuse existing components.
- Extend applications with fewer changes.

## Important Note

SOLID principles are design guidelines, not strict
rules that must be applied everywhere.

Use them when they make your software easier to
understand, maintain and extend.
