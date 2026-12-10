import os
import streamlit as st

FILEPATH = "todos.txt"

def verify_archive():
    if not os.path.exists(FILEPATH):
        with open(FILEPATH, 'w') as file:
            pass


def get_todos(file_path=FILEPATH):
    """ Read a text file and return the list of
    to-do items.
    """
    with open(file_path, "r") as file:
        todos_local = file.readlines()
    return todos_local

def write_todos(todos_arg, file_path=FILEPATH):
    """ Write the to-do items list to a text file. """
    with open(file_path, "w") as file:
        file.writelines(todos_arg)
