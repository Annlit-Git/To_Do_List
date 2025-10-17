from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "a-secure-random-key"  # for flash messages

# In-memory task list (reset on server restart)
tasks = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        task = request.form.get("task", "").strip()
        if not task:
            flash("Please enter a valid task.", "error")
        else:
            tasks.append(task)
            flash("Task added successfully!", "success")
        return redirect(url_for("index"))
    return render_template("index.html", tasks=tasks)

@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    if 0 <= task_id < len(tasks):
        deleted = tasks.pop(task_id)
        flash(f"Deleted: {deleted}", "info")
    return redirect(url_for("index"))

@app.route("/clear")
def clear_tasks():
    if tasks:
        tasks.clear()
        flash("All tasks cleared!", "warning")
    else:
        flash("No tasks to clear.", "error")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
