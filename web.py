import functions
import streamlit as st

functions.verify_archive()
todos = functions.get_todos()

def add_todo():
    new_todo = st.session_state["new_todo"] + "\n"
    todos.append(new_todo)
    functions.write_todos(todos)
    st.session_state["new_todo"] = ""

st.title("Todo App")
st.subheader("This is my todo app")
st.text("This is to improve your productivity")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(label=todo, key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()



st.text_input(label="",
              placeholder="Add a todo",
              on_change=add_todo,
              key="new_todo"
              )