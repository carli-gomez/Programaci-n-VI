import flet as ft
import sqlite3
from database import DB_NAME, inicializar_bd

def login_view(page: ft.Page, on_login_success):
    inicializar_bd()

    email = ft.TextField(label="Correo electrónico", width=300)
    contrasena = ft.TextField(label="Contraseña", password=True, can_reveal_password=True, width=300)

    def verificar_login(e):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE email=? AND contrasena=?", (email.value, contrasena.value))
        usuario = cursor.fetchone()
        conn.close()

        if usuario:
            page.snack_bar = ft.SnackBar(ft.Text(f"Bienvenida, {usuario[1]} 💗"), open=True)
            on_login_success(usuario[0], usuario[1])  # id_usuario, nombre
        else:
            page.snack_bar = ft.SnackBar(ft.Text("❌ Credenciales incorrectas."), open=True)
        page.update()

    boton_ingresar = ft.ElevatedButton(
        text="Iniciar sesión",
        on_click=verificar_login,
        bgcolor="#e75480",
        color="white",
        width=300
    )

    login_column = ft.Column(
        [
            ft.Text("🔒 Iniciar sesión", size=28, weight=ft.FontWeight.BOLD, color="#b03060"),
            email,
            contrasena,
            boton_ingresar
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=15
    )

    return ft.Container(
        content=login_column,
        alignment=ft.alignment.center,
        expand=True
    )
