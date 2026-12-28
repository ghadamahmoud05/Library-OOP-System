LIBRARY MANAGEMENT SYSTEM
Object-Oriented Programming Project
Python
Java
OOP
Tests
Advanced Programming | Fall 2026
01. Project Overview
An academic Library Management System designed
to demonstrate the fundamental principles of
Object-Oriented Programming using Python and Java.
The system manages library items, members,
borrowing, returning, and overdue fines.
02. Main Features
Library catalog management.
Books, magazines, and DVDs.
Student and teacher membership.
Borrowing and returning operations.
Automatic overdue fine calculation.
Membership-based borrowing limits.
Search by title or author.
Custom exception handling.
13 automated Python unit tests.
03. OOP Principles
Principle Implementation
Encapsulation Private attributes
Inheritance Item and member subclasses
Polymorphism Loan periods and fine calculation
Abstraction LibraryItem and Member
04. System Architecture
classDiagram
    LibraryItem <|-- Book
    LibraryItem <|-- Magazine
    LibraryItem <|-- DVD
    Member <|-- Student
    Member <|-- Teacher
    Library *-- Catalog
    Catalog o-- LibraryItem
    Library o-- Member
    Loan --> LibraryItem
    Loan --> Member
05. Business Rules
Item Loan Period Daily Fine
Book 14 days 0.50
Magazine 7 days 0.25
DVD 3 days 2.00
DVD fines are capped at 20.00.
Member Loan Limit Fine Factor
Student 3 100%
Teacher 5 50%
06. Project Structure
Library-Management-System/
├── Python/
│   ├── library_system.py
│   └── test_library.py
├── Java/
│   └── Main.java
├── Documentation/
│   └── Project_Report.pdf
└── README.md
07. Getting Started
Python
cd Python
python library_system.py
Unit Tests
python test_library.py
Java (JDK 11+)
cd Java
java Main.java
The Python version implements the complete
core system. The Java version demonstrates
the fundamental OOP classes for comparison.
08. Testing
The Python implementation includes 13
automated unit tests covering:
Abstract classes and encapsulation.
Polymorphic fine calculation.
Borrowing limits.
Item availability.
Returning operations.
Search and exception handling.
09. Documentation
View Academic Project Report
10. Project Authors
Student Student ID
Ghada Mahmoud Alhmali 23142013
Taqwa Ezzeddin Alhmali 23142014
Course: Advanced Programming
Semester: Fall 2026
Developed for academic purposes — 2026
