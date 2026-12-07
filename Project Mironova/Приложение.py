import flet as ft

def main(page: ft.Page):
    # Настройки экрана
    page.title = "Моё приложение"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Переменная для хранения данных
    counter = ft.Text(value="0", size=40, weight=ft.FontWeight.BOLD)

    def add_click(e):
        counter.value = str(int(counter.value) + 1)
        page.update()

    # Сборка интерфейса (в новых версиях используется ft.Button)
    page.add(
        ft.Text("Нажмите на кнопку:", size=20),
        counter,
        ft.Button(content="Добавить +1", on_click=add_click),
    )

# Запуск приложения в новой версии Flet
ft.run(main)
