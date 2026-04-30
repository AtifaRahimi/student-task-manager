from flask import Flask, request

app = Flask(__name__)

tasks = [
    "Database Assignment",
    "Docker Homework",
    "Topological Sort Project"
]

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        new_task = request.form.get("task")
        if new_task:
            tasks.append(new_task)

    task_list = "".join(f"<li>{task}</li>" for task in tasks)

    return f'''
    <h1>Student Task Manager</h1>

    <form method="POST">
        <input type="text" name="task" placeholder="Enter new task">
        <button type="submit">Add Task</button>
    </form>

    <ul>
        {task_list}
    </ul>
    '''

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)