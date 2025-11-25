import pytest

def test_add_task():
    from Src.todo import TodoList
    todo = TodoList()
    task = todo.add_task("Test Task", "This is a test task.")
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "This is a test task."
    assert task.status == "todo"

def test_remove_task():
    from Src.todo import TodoList
    todo = TodoList()
    task = todo.add_task("Test Task", "This is a test task.")
    assert todo.remove_task(task.id) == True
    assert todo.get_task(task.id) is None

def test_get_task():
    from Src.todo import TodoList
    todo = TodoList()
    task = todo.add_task("Test Task", "This is a test task.")
    fetched_task = todo.get_task(task.id)
    assert fetched_task is not None
    assert fetched_task.id == task.id
    assert fetched_task.title == task.title
    assert fetched_task.description == task.description 

    def test_update_status():
        from Src.todo import TodoList
        todo = TodoList()
        task = todo.add_task("Test Task", "This is a test task.")
        assert todo.update_status(task.id, "in_progress") == True
        assert todo.get_task(task.id).status == "in_progress"
        assert todo.update_status(task.id, "done") == True
        assert todo.get_task(task.id).status == "done"
        assert todo.update_status(task.id, "invalid_status") == False  

        def test_get_all_tasks():
            from Src.todo import TodoList
            todo = TodoList()
            task1 = todo.add_task("Task 1", "First task.")
            task2 = todo.add_task("Task 2", "Second task.")
            all_tasks = todo.get_all_tasks()
            assert len(all_tasks) == 2
            assert all_tasks[0].id == task1.id
            assert all_tasks[1].id == task2.id

def test_filter_tasks():    
    from Src.todo import TodoList
    todo = TodoList()
    task1 = todo.add_task("Task 1", "First task.")
    task2 = todo.add_task("Task 2", "Second task.")
    todo.update_status(task2.id, "in_progress")
    todo.update_status(task1.id, "done")

    done_tasks = todo.filter_tasks("done")
    in_progress_tasks = todo.filter_tasks("in_progress")
    todo_tasks = todo.filter_tasks("todo")

    assert len(done_tasks) == 1
    assert done_tasks[0].id == task1.id

    assert len(in_progress_tasks) == 1
    assert in_progress_tasks[0].id == task2.id

    assert len(todo_tasks) == 0

 