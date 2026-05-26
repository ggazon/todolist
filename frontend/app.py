import flet as ft
import requests

API_URL = "http://127.0.0.1:8000"


def main(page: ft.Page):

    page.title = "Todo App"

    page.theme_mode = "light"

    page.scroll = "auto"

    tasks_column = ft.Column()

    # Загрузка задач
    def load_tasks():

        tasks_column.controls.clear()

        response = requests.get(f"{API_URL}/tasks")

        tasks = response.json()

        for task in tasks:

            # Обновление задачи
            def toggle_task(e, task_id=task["id"]):

                updated_data = {
                    "title": task["title"],
                    "description": task["description"],
                    "priority": task["priority"],
                    "category": task["category"],
                    "deadline": task["deadline"],
                    "completed": e.control.value
                }

                requests.put(
                    f"{API_URL}/tasks/{task_id}",
                    json=updated_data
                )

                load_tasks()

            # Цвет статуса
            status_color = "blue"

            if task["status"] == "completed":
                status_color = "green"

            elif task["status"] == "overdue":
                status_color = "red"
            # Удаление задачи
            def delete_task(e, task_id=task["id"]):

                requests.delete(
                    f"{API_URL}/tasks/{task_id}"
                )

                load_tasks()
            task_card = ft.Card(
                content=ft.Container(
                    content=ft.Column([

                        ft.Row([
                            ft.Checkbox(
                                value=task["completed"],
                                on_change=toggle_task
                            ),

                            ft.Text(
                                task["title"],
                                size=20,
                                weight="bold"
                            )
                        ]),

                        ft.Text(
                            f"Категория: {task['category']}"
                        ),

                        ft.Text(
                            f"Приоритет: {task['priority']}"
                        ),

                        ft.Text(
                            f"Статус: {task['status']}",
                            color=status_color
                        ),
                        ft.Row([

                            ft.ElevatedButton(
                                "Удалить",
                                color="white",
                                bgcolor="red",
                                on_click=delete_task
                            )

                        ])

                    ]),
                    padding=15
                )
            )


            tasks_column.controls.append(task_card)

        page.update()

    # Поля формы
    title_field = ft.TextField(
        label="Название задачи"
    )

    description_field = ft.TextField(
        label="Описание"
    )

    priority_field = ft.Dropdown(
        label="Приоритет",
        options=[
            ft.dropdown.Option("high"),
            ft.dropdown.Option("medium"),
            ft.dropdown.Option("low")
        ]
    )

    category_field = ft.Dropdown(
        label="Категория",
        options=[
            ft.dropdown.Option("study"),
            ft.dropdown.Option("work"),
            ft.dropdown.Option("home")
        ]
    )

    deadline_field = ft.TextField(
        label="Deadline (2026-05-30T18:00:00)"
    )

    # Создание задачи
    def create_task(e):

        task_data = {
            "title": title_field.value,
            "description": description_field.value,
            "priority": priority_field.value,
            "category": category_field.value,
            "deadline": deadline_field.value
        }

        requests.post(
            f"{API_URL}/tasks",
            json=task_data
        )

        # Очистка формы
        title_field.value = ""
        description_field.value = ""
        deadline_field.value = ""

        load_tasks()

    create_button = ft.ElevatedButton(
        "Создать задачу",
        on_click=create_task
    )

    # Интерфейс
    page.add(

        ft.Text(
            "TODO APP",
            size=30,
            weight="bold"
        ),

        title_field,
        description_field,
        priority_field,
        category_field,
        deadline_field,

        create_button,

        ft.Divider(),

        tasks_column
    )

    load_tasks()


ft.app(target=main)