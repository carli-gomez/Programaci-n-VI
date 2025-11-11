import flet as ft
import sqlite3
from database import inicializar_bd, DB_NAME
from login import login_view

def main(page: ft.Page):
    page.title = "Estudio Fotográfico - Carli Photograph"
    page.scroll = ft.ScrollMode.AUTO
    page.bgcolor = "#fff0f5"
    inicializar_bd()

    contenido = ft.Column(expand=True, horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=20)

    # ----------------- FUNCIONES -----------------
    def mostrar_servicios():
        contenido.controls.clear()
        contenido.controls.append(ft.Text("Nuestros Servicios", size=30, weight=ft.FontWeight.BOLD, color="#b03060"))

        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT nombre, descripcion, precio FROM servicios")
        servicios = cursor.fetchall()
        conn.close()

        lista_servicios = ft.ResponsiveRow(spacing=20, run_spacing=20)
        for nombre, desc, precio in servicios:
            lista_servicios.controls.append(
                ft.Container(
                    col={"sm": 12, "md": 6, "lg": 4},
                    content=ft.Column([
                        ft.Text(nombre, size=17, weight=ft.FontWeight.W_500, text_align=ft.TextAlign.CENTER, color="#b03060"),
                        ft.Text(desc, size=16, color="black", text_align=ft.TextAlign.CENTER),
                        ft.Text(f"Precio: {precio} Gs", color="#FF69B4", size=16, text_align=ft.TextAlign.CENTER)
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=8),
                    padding=10,
                    border_radius=15,
                    bgcolor="white",
                    shadow=ft.BoxShadow(blur_radius=12, color=ft.Colors.PINK_200)
                )
            )
        contenido.controls.append(lista_servicios)
        page.update()

    def mostrar_perfil():
        contenido.controls.clear()
        contenido.controls.append(ft.Text("Perfil de la Fotógrafa", size=28, weight=ft.FontWeight.BOLD, color="#FF69B4"))

        imagenes = ft.Row(
            controls=[ft.Container(
                content=ft.Image(
                    src="https://cdn.pixabay.com/photo/2016/11/29/09/32/woman-1867092_1280.jpg",
                    width=250,
                    height=250,
                    fit=ft.ImageFit.COVER,
                    border_radius=125
                ),
                padding=5,
                border=ft.border.all(5, "#228B22"),
                border_radius=125
            )],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=30
        )

        info = ft.Column(
            [
                ft.Text("Nombre: Carla Gómez", color="black", size=18),
                ft.Text("Especialidad: Fotografía de eventos y retratos", color="black", size=18),
                ft.Text("Experiencia: 8 años", color="black", size=18),
                ft.Text("Teléfono: +595 971 456 789", color="black", size=18),
                ft.Text("Email: carla.gomez@fotografia.com", color="black", size=18),
            ],
            spacing=8,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )

        contenido.controls.append(ft.Column([imagenes, info], spacing=25, horizontal_alignment=ft.CrossAxisAlignment.CENTER))
        page.update()

    def mostrar_contacto():
        contenido.controls.clear()
        contenido.controls.append(ft.Text("Contáctanos 💌", size=30, weight=ft.FontWeight.BOLD, color="#b03060"))

        nombre = ft.TextField(label="Nombre completo", width=350)
        email = ft.TextField(label="Correo electrónico", width=350)
        mensaje = ft.TextField(label="Mensaje o tipo de sesión", multiline=True, min_lines=3, width=350)

        def enviar_click(e):
            if nombre.value and email.value and mensaje.value:
                page.snack_bar = ft.SnackBar(ft.Text("💖 Tu mensaje ha sido enviado. ¡Gracias por contactar a Carla Gómez!"), open=True)
            else:
                page.snack_bar = ft.SnackBar(ft.Text("⚠️ Por favor completa todos los campos."), open=True)
            page.update()

        boton_enviar = ft.ElevatedButton(
            "Enviar mensaje",
            on_click=enviar_click,
            color="white",
            bgcolor="#ff69b4",
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
        )

        formulario = ft.Column([nombre, email, mensaje, boton_enviar], spacing=15,
                               horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                               alignment=ft.MainAxisAlignment.CENTER)
        contenido.controls.append(ft.Row([formulario], alignment=ft.MainAxisAlignment.CENTER))
        page.update()

    def hacer_pedido(id_usuario):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT id_servicio, nombre FROM servicios")
        servicios = cursor.fetchall()
        conn.close()

        opciones = [ft.dropdown.Option(str(s[0]), s[1]) for s in servicios]
        servicio_select = ft.Dropdown(label="Selecciona un servicio", options=opciones, width=300)

        def confirmar_pedido(e):
            if servicio_select.value:
                conn = sqlite3.connect(DB_NAME)
                cursor = conn.cursor()
                cursor.execute("INSERT INTO pedidos (id_usuario, id_servicio, fecha_pedido) VALUES (?, ?, date('now'))",
                               (id_usuario, servicio_select.value))
                conn.commit()
                conn.close()
                page.snack_bar = ft.SnackBar(ft.Text("📸 Pedido registrado con éxito"), open=True)
            else:
                page.snack_bar = ft.SnackBar(ft.Text("⚠️ Selecciona un servicio."), open=True)
            page.update()

        contenido.controls.clear()
        contenido.controls.append(ft.Text("🛍️ Realizar pedido", size=28, weight=ft.FontWeight.BOLD, color="#b03060"))

        pedido_col = ft.Column([servicio_select,
                                ft.ElevatedButton("Confirmar pedido", on_click=confirmar_pedido, bgcolor="#e75480", color="white")],
                               horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                               alignment=ft.MainAxisAlignment.CENTER)
        contenido.controls.append(ft.Row([pedido_col], alignment=ft.MainAxisAlignment.CENTER))
        page.update()

    # ----------------- INTERFAZ POST LOGIN -----------------
    def mostrar_principal(id_usuario, nombre):
        contenido.controls.clear()
        contenido.controls.append(ft.Text(f"💗 Bienvenida, {nombre}", size=22, color="#b03060"))

        # Agregar opción de Cerrar sesión
        opciones_menu = ["Servicios", "Perfil", "Contacto", "Hacer pedido", "Cerrar sesión"]
        dropdown = ft.Dropdown(width=200, options=[ft.dropdown.Option(op) for op in opciones_menu], value="Servicios")

        def menu_change(e):
            if dropdown.value == "Servicios":
                mostrar_servicios()
            elif dropdown.value == "Perfil":
                mostrar_perfil()
            elif dropdown.value == "Contacto":
                mostrar_contacto()
            elif dropdown.value == "Hacer pedido":
                hacer_pedido(id_usuario)
            elif dropdown.value == "Cerrar sesión":
                contenido.controls.clear()
                page.controls.clear()
                contenido.controls.append(login_view(page, mostrar_principal))
                page.add(contenido)
                page.update()

        dropdown.on_change = menu_change

        barra_superior = ft.Container(
            bgcolor="#e75480",
            padding=15,
            content=ft.Row([ft.Text(f"💗 Bienvenida, {nombre}", size=24, weight=ft.FontWeight.BOLD, color="white"), dropdown],
                           alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
        )

        page.controls.clear()
        page.add(ft.Column([barra_superior, contenido], spacing=30))

        mostrar_servicios()

    # ----------------- LOGIN -----------------
    contenido.controls.append(login_view(page, mostrar_principal))
    page.add(contenido)

ft.app(target=main)
