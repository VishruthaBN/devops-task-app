from flask import Flask, jsonify, redirect, render_template, request, url_for

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Initialize GitHub repository", "done": True},
    {"id": 2, "title": "Configure multi-stage CI/CD pipeline", "done": False},
]


@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("task", "").strip()
    if title:
        next_id = max((t["id"] for t in tasks), default=0) + 1
        tasks.append({"id": next_id, "title": title, "done": False})
    return redirect(url_for("home"))


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break
    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return redirect(url_for("home"))


@app.route("/health")
def health():
    return jsonify({"status": "healthy", "task_count": len(tasks)}), 200


if __name__ == "__main__":
    app.run()
