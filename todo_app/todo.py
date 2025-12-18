tasks = []
next_id = 1

def add_task(title):
    global next_id
    task = {"id": next_id, "title": title, "completed": False}
    tasks.append(task)
    next_id += 1
    return task

def get_tasks():
    return tasks



def mark_complete(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return True
    return False


def update_task(task_id, new_title):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = new_title
            return True
    return False


def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True
    return False
