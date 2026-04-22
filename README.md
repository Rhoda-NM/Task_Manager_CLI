# 🧠 Task Manager CLI — Python Backend Project

A modular **Command-Line Task Manager** built in Python to demonstrate core backend engineering concepts including system design, data persistence, and clean architecture.

This project is intentionally structured like a **mini backend system**, not just a script.

---

## 🚀 Live Demo (CLI)

```bash
$ python main.py

Task Manager
1. Add Task
2. Remove Task
3. Mark Task Completed
4. Mark Task Incomplete
5. List Tasks
6. Search Tasks
7. Exit
```

---

## 📸 Screenshots

### 📋 Task List

```
ID: 1 | [✗] Study Python | Due: 25/04/2026
ID: 2 | [✓] Build Project | Due: 20/04/2026 (Overdue)
```

### 🔍 Search Results

```
Search Results:
ID: 1 | [✗] Study Python
```

### ➕ Add Task

```
Enter task title: Learn Flask
Enter due date (DD/MM/YYYY): 30/04/2026
Task added successfully.
```

---

## 🏗️ Architecture Overview

This project follows a **layered backend structure**:

```text
[ CLI Interface ]  → main.py
        ↓
[ Application Logic ] → manager.py
        ↓
[ Domain Model ] → task.py
        ↓
[ Persistence Layer ] → storage.py (JSON)
```

---

### 🔹 1. CLI Layer (`main.py`)

Handles:

* User input
* Display formatting
* Interaction flow

👉 No business logic here — only orchestration.

---

### 🔹 2. Application Layer (`manager.py`)

Handles:

* Task creation
* ID management
* Search and filtering
* Validation logic

👉 This is the **core system brain**.

---

### 🔹 3. Domain Layer (`task.py`)

Represents:

* Task entity
* Behavior (complete, incomplete)
* Serialization (`to_dict`, `from_dict`)

👉 Encapsulates data + behavior.

---

### 🔹 4. Persistence Layer (`storage.py`)

Handles:

* Saving tasks to JSON
* Loading tasks from JSON

👉 Simulates a database layer.

---

## ⚙️ Features

* ✅ Add tasks with due dates
* ✔️ Mark tasks complete/incomplete
* ❌ Delete tasks
* 🔍 Search tasks by keyword
* 💾 Persistent storage (JSON)
* ⚠️ Overdue task detection
* 🧱 Modular architecture

---

## 🧪 Technical Highlights

### ✔ Object-Oriented Design

```python
class Task:
    def mark_complete(self):
        self.completed = True
```

### ✔ Separation of Concerns

* UI logic separated from business logic
* Data model separated from storage

### ✔ Data Validation

* Prevents empty task titles
* Handles invalid date formats safely

### ✔ Fault Tolerance

* Gracefully handles:

  * Missing files
  * Corrupt JSON
  * Invalid user input

---

## 📂 Project Structure

```bash
task_manager/
│
├── main.py        # CLI interface
├── manager.py     # Business logic
├── task.py        # Task model
├── storage.py     # File handling (JSON)
└── tasks.json     # Persistent data (auto-created)
```

---

## ⚙️ Installation & Setup

```bash
git clone <your-repo-url>
cd task_manager
python main.py
```

---

## 📅 Due Date Format

```text
DD/MM/YYYY
```

Example:

```text
25/04/2026
```

---

## ⚠️ Design Decisions

### Why JSON instead of a database?

* Keeps the project simple
* Focuses on architecture and logic
* Easily replaceable with PostgreSQL later

---

### Why IDs instead of list index?

* Stable references
* Prevents bugs when deleting tasks
* Matches real-world database behavior

---

### Why modular structure?

* Scalability
* Maintainability
* Mimics real backend systems

---

## 🔥 Future Improvements

### Backend Evolution

* Convert to Flask REST API
* Add JWT authentication
* Replace JSON with PostgreSQL

### Product Features

* Task editing
* Priority levels
* Due date validation with `datetime`
* User accounts (multi-user system)

### System Design Expansion

* Add caching layer
* Introduce background jobs (reminders)
* Build API rate limiting

---

## 📈 What This Project Demonstrates

This project is designed to showcase:

* Backend system thinking
* Clean code structure
* Data lifecycle handling
* Error handling and validation
* Readiness for real-world scaling

---

## 👤 Author

**Rhoda Njeri**
Full-Stack Developer (React + Flask)
Building systems that scale 🚀

---

## ⭐ Final Note

This is not just a CLI app —
it’s a **foundation for a full backend system**.

Next step:
👉 Convert this into a Flask API
👉 Then connect a React frontend
