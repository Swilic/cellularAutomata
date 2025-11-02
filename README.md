# What is this project about
This is only a side project that I construct only when I have some time.

The structure of this project is based on a package python version.
Packages a constructed such as:
```
├── cellularAutomata
│   └── langton
│       ├── __pycache__
│       ...
│       └── main.py
```
Where after `cellularAutomata` folder you should have all automata that have been made already.
Therefore, in all folder that contains the code for the automate, you should have the `main.py` file.
This is the point entry for this particular automata.

---

# Getting start with the program
I use the [uv](https://docs.astral.sh/uv/getting-started/installation/) package manager for python project.
After you have downloaded it so you can you use it.

## Starting an automata
Before starting an automata, you should synchronize the dependencies.
- `uv sync`
Then you have start an automata doing like this:
- `uv run -m cellularAutomata.<folder>.main` where \<folder\> is the name of the folder of the automata you want to start.
