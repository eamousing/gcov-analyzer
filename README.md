# gcov-analyzer

`gcov-analyzer` is a CLI tool to analyze `.gcov` files.

`gcov-analyzer` was written to produce simple code coverage reports for programs written in Fortran.

## Features
- Summarize coverage across multiple `.gcov` files
- Generate detailed reports for each file, including:
    - Uncovered lines
    - Procedures and their call counts
    - Unused procedures

## Installation

Clone and install using pip:

```bash
python3 -m venv .venv --upgrade-deps
source .venv/bin/activate
pip install -e ./
```

## Usage

`gcov-analyzer` requires a directory containing `.gcov` files to analyze, and an output directory:

```bash
gcov-analyzer -i "<gcov-files-directory>" -o "<output-directory>"
```

## Generating `.gcov` files

The following is a simple example of generating the `.gcov` files using `gfortran`. 

> Note that `gcov-analyzer` has only been tested with `gfortran` version 14.2.0.

```bash
# First, compile the program to generate the .o and .gcno files:
gfortran -c -fprofile-arcs -ftest-coverage my_module.f90 my_program.f90 -o my_program

# Then, run the program to generate the .gcda files:
./my_program

# Last, generate the .gcov files (if in a single directory, 'gcov -o ./ *.o' will work):
find ./ -type f -name "*.o" -execdir gcov -o ./ {};
```

## See also

Other software for analyzing `.gcov` output:
- [gcovr - generate GCC code coverage reports](https://github.com/gcovr/gcovr)


