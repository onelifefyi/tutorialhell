from fastapi import FastAPI

app = FastAPI()

all_todos = [
    {"todo_id": 1, "todo_name": "Sports", "todo_desc": "Go to the gym"},
    {"todo_id": 2, "todo_name": "Read", "todo_desc": "Read 10 pages"},
    {"todo_id": 3, "todo_name": "Shop", "todo_desc": "Buy rtx 5090"},
    {"todo_id": 4, "todo_name": "Study", "todo_desc": "Study fastapi"},
    {"todo_id": 5, "todo_name": "Meditate", "todo_desc": "Deep breath 5 mins"}
]

# GET: to read
@app.get("/")
def index():
    return {"message": "Hello World"}

@app.get("/todos/{todo_id}")
def get_todo(todo_id):
    for todo in all_todos:
        if todo["todo_id"] == int(todo_id):
            return {"Type": todo["todo_name"], "Task": todo["todo_desc"]}
    return {"message": "task not found"}

# @app.get("/todos")
# def get_todos(first_n = None):
#     if first_n:
#         return all_todos[:int(first_n)]
#     else:
#         return all_todos

# above, either manually cast to int if required, or we can specify
# fastapi enforces typehints (unlike std python where it's just - hint)

@app.get("/todos")
def get_todos(first_n: int = None):
        if first_n:
            return all_todos[:first_n]
        else:
            return all_todos


# POST: to add
@app.post("/todos")
def create_todo(todo: dict):
    new_todo_id = max([todo["todo_id"] for todo in all_todos]) + 1

    new_todo = {
        "todo_id": new_todo_id,
        "todo_name": todo["todo_name"],
        "todo_desc": todo["todo_desc"]
    }

    all_todos.append(new_todo)
    return new_todo


# PUT: to update
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, updated_todo: dict):
    for todo in all_todos:
        if todo["todo_id"] == todo_id:
            todo["todo_id"] = updated_todo["todo_id"]
            todo["todo_name"] = updated_todo["todo_name"]
            todo["todo_desc"] = updated_todo["todo_desc"]
            return {"message": "updated todo"}
    return {"message": "Error"}

# DELETE: to delete
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for index, todo in enumerate(all_todos):
        if todo["todo_id"] == todo_id:
            all_todos.pop(index)
            return {"message": "delete success"}
    return {"message": "error"}
