# Day 2 – Python for Machine Learning

## 1. Learning Objectives

By the end of this session, students will understand:

- Python libraries
- pip package manager
- uv Python package and project manager
- Virtual environments
- Jupyter Notebook
- NumPy
- Pandas
- Matplotlib
- Modern Python project management workflow

## 2. Why Python for Machine Learning?

Python is a popular programming language used in Artificial Intelligence, Machine Learning and Data Science.

### Reasons

1. Easy to learn.
2. Simple syntax.
3. Large number of libraries.
4. Supports data analysis.
5. Supports Machine Learning algorithms.
6. Has a large developer community.

### Real-Life Applications

- Predicting house prices.
- Detecting spam emails.
- Analyzing business sales.
- Recommending products.
- Predicting student performance.

## 3. Python Libraries

**Definition:** A Python library is a collection of pre-written code that helps developers perform specific tasks.

### Important Libraries

| Library | Purpose |
|---|---|
| NumPy | Numerical calculations |
| Pandas | Data analysis |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| TensorFlow | Deep Learning |
| PyTorch | Deep Learning |

### Importing a Library

Syntax:

```python
import library_name
```

Example:

```python
import math

print(math.sqrt(25))
```

Output:

```text
5.0
```

## 4. What is pip?

**Definition:** pip is Python's package installer. It installs and manages Python packages from package repositories such as PyPI.

### Important pip Commands

Check pip version:

```bash
python -m pip --version
```

Install a package:

```bash
python -m pip install numpy
```

Install multiple packages:

```bash
python -m pip install numpy pandas matplotlib seaborn scikit-learn jupyter
```

Display installed packages:

```bash
python -m pip list
```

Uninstall a package:

```bash
python -m pip uninstall numpy
```

### Advantages of pip

- Simple package installation.
- Supported throughout the Python ecosystem.
- Works with virtual environments.
- Commonly used in existing Python projects.

## 5. What is uv?

**Definition:** uv is a fast Python package and project manager developed by Astral. It can manage Python versions, virtual environments, dependencies and project lockfiles.

It provides several Python development tools in one application.

### Why use uv?

1. Fast package installation.
2. Creates virtual environments.
3. Manages project dependencies.
4. Supports dependency lockfiles.
5. Can install and manage Python versions.
6. Provides a modern project workflow.

### pip vs uv

| Feature | pip | uv |
|---|---|---|
| Install packages | Yes | Yes |
| Create virtual environments | Uses venv separately | Yes |
| Dependency management | Basic | Project-based |
| Lockfile workflow | Not built in | Yes |
| Python version management | Limited | Yes |
| Installation speed | Normal | Generally faster |
| Project management | Requires additional tools | Built-in project workflow |

### Which is better?

Both are useful.

- **pip:** Important standard package installer. Students should learn it.
- **uv:** Recommended for new projects where fast installation, dependency management and reproducible environments are useful.

Many companies still use pip, Poetry, Conda and other tools. uv is a modern and increasingly adopted option, but it has not replaced pip everywhere.

## 6. Install uv in Windows

### Step 1: Open VS Code Terminal

Check whether uv is already installed:

```bash
uv --version
```

### Step 2: Install uv

Using Windows Package Manager:

```bash
winget install --id=astral-sh.uv -e
```

Alternatively, using PowerShell:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

If the command is not recognized after installation, restart the terminal.

### Step 3: Verify Installation

```bash
uv --version
```

Expected output will show the installed uv version.

Official documentation:

https://docs.astral.sh/uv/

## 7. Create a Python Project Using uv

### Step 1: Create a project

```bash
uv init ml-project
```

### Step 2: Enter the project folder

```bash
cd ml-project
```

### Step 3: Check project files

A typical project contains:

```text
ml-project/
│
├── .python-version
├── pyproject.toml
└── main.py
```

### Step 4: Install Python libraries

```bash
uv add numpy pandas matplotlib seaborn scikit-learn jupyter
```

### Step 5: Run the Python program

```bash
uv run main.py
```

### Step 6: Start Jupyter Notebook

```bash
uv run jupyter notebook
```

### Important Files

| File | Purpose |
|---|---|
| pyproject.toml | Stores project information and dependencies |
| uv.lock | Locks exact dependency versions |
| .python-version | Specifies the project's Python version |
| main.py | Main Python program |

**Note:** uv automatically manages the project's virtual