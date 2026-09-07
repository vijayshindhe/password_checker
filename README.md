# Password Strength Analyzer

## Overview

Password Strength Analyzer is a Python-based cybersecurity tool that evaluates the strength of user-entered passwords. The tool analyzes password length, complexity, uniqueness, and password reuse while providing suggestions for improving password security.

This project was developed to demonstrate password security concepts, cryptographic hashing, and secure password management techniques.

## Features

* Password length analysis
* Uppercase and lowercase character detection
* Number validation
* Special character detection
* Common password detection
* Password strength scoring
* Password strength meter
* Estimated password crack time
* Strong password suggestions
* SHA-256 password hashing
* Password reuse detection using SQLite database
* Simple progress bar animation

## Technologies Used

* Python 3
* SQLite
* Hashlib
* Regular Expressions (re)

## Project Structure

```text
password_checker/
│
├── password_checker.py
├── password_history.db
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/vijayshindhe/password_checker.git
```

Move into the project directory:

```bash
cd password_checker
```

## Run the Project

```bash
python3 password_checker.py
```

## Example Output

```text
=======================================================
          PASSWORD STRENGTH ANALYZER
=======================================================

Enter a password: Hello@123

Analyzing Password Security...

[██████████] 100%

-------------------------------------------------------
             PASSWORD ANALYSIS REPORT
-------------------------------------------------------

Password Length : 9 characters
Strength        : STRONG
Score           : 8/8
Strength Meter  : [████████]
Security Status : Secure
Estimated Crack Time : Many Years

Password is unique and stored securely.

Good luck and stay secure! 🔐
```

## Learning Outcomes

* Password security principles
* Password strength analysis
* Cryptographic hashing with SHA-256
* Database integration using SQLite
* Secure password storage techniques
* Python programming for cybersecurity applications

## Future Enhancements

* Graphical User Interface (GUI)
* Password breach database integration
* Advanced entropy calculations
* Web-based implementation using Flask
* Password security dashboard

## Author

Vijay Kumar Shindhe
