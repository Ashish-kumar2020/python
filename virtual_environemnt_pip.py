# What is pip?
# pip is Python package installer. and it allows us to install third party libraries.
# ex - pip install library_name

# When you run pip install numpy, pip downloads the NumPy package and installs it into the Python environment associated with that pip executable.[Whichever Python environment your terminal is currently using, python -m pip install numpy installs NumPy into that environment.]


# Virtual Environments?
# Imagine working on 2 projects:
    # Project A requires Numpy v1
    # Project B requires Numpy v2
# if both projects share the same Python installation and package environment, thier dependencoes can conflict.
# So to solve this issue we use virtual environment - it can creates an isolated Python environment for Project
# With Virtual Environment
# Project A -> Numpy v1
# Project B -> Numpy v2

# How to create a virtual environment
# python3 -m venv .venv
# How does this work?
# - python3 invokes the Python interpreter.
# - -m venv runs Python's built-in virtual environment module.
# - .venv is the directory where the isolated environment is created.

import numpy as np

numbers = np.array([10,20,30,40])
print(numbers)
print(numbers.mean())