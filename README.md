# Python OOP Practice: From Basics to Advanced Concepts
![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![OOP](https://img.shields.io/badge/Object--Oriented-100%25-orange)
![Status](https://img.shields.io/badge/status-completed-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

A comprehensive collection of solved Object-Oriented Programming exercises in Python. This repository showcases practical implementation of core OOP principles through progressively challenging tasks.

## 🏗️ Project Structure

The repository is organized into six logical modules, each focusing on specific OOP concepts:

| Module | Core Concepts Covered |
|--------|----------------------|
| **[lesson1_oop_basics/](lesson1_oop_basics/)** | Classes & Objects, Instance methods, Attributes |
| **[lesson2_access_control_and_decorators/](lesson2_access_control_and_decorators/)** | Public/Private attributes, Properties (`@property`), Class/Static methods, Decorators |
| **[lesson3_magic_methods/](lesson3_magic_methods/)** | Magic methods, Operator overloading, Context managers |
| **[lesson4_inheritance_polymorphism/](lesson4_inheritance_polymorphism/)** | Inheritance, Method overriding, Polymorphism |
| **[lesson5_multiple_inheritance_slots/](lesson5_multiple_inheritance_slots/)** | Multiple inheritance, Method Resolution Order (MRO), `__slots__` optimization |
| **[lesson6_exceptions_handling/](lesson6_exceptions_handling/)** | Exception handling in OOP, Custom validation, Error recovery |

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- No external dependencies required

### Running Examples
Each module contains standalone examples. Run any file directly:
```bash
# Example: Run the BankAccount demo
python lesson2_access_control_and_decorators/bankaccount.py

# Example: Test the Timer context manager
python lesson3_magic_methods/timer.py
```

## 📚 Key Learning Outcomes

Through these exercises, I've demonstrated practical understanding of:

### 🎯 **Fundamental OOP Principles**
- **Encapsulation**: Using private/protected attributes with getters/setters
- **Inheritance**: Creating class hierarchies and extending functionality
- **Polymorphism**: Implementing method overriding for different behaviors

### 🐍 **Python-Specific Features**
- **Property Decorators**: Using `@property`, `@setter`, `@deleter` for controlled attribute access
- **Magic Methods**: Implementing `__call__`, `__add__`, `__enter__/__exit__` for custom behavior
- **Class & Static Methods**: Creating factory methods and utility functions
- **Context Managers**: Resource management with `with` statement

### ⚡ **Advanced Techniques**
- **Multiple Inheritance**: Handling Method Resolution Order (MRO)
- **Memory Optimization**: Using `__slots__` for performance-critical classes
- **Robust Error Handling**: Input validation and exception handling in constructors
- **Operator Overloading**: Customizing mathematical operations for custom classes

### 🛠️ ***Development Notes***
This repository follows a dual-branch structure:
- `main` **branch**: Contains the original problem statements (clean template)
- `solutions` **branch**: Contains my complete implementations


## 📄 License

MIT Licensed. See [LICENSE](LICENSE) for full text.

---

*Developed as part of a structured Python OOP curriculum. Each module represents approximately 10-15 hours of focused practice.*