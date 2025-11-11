import sqlite3

DB_NAME = "carli_photograph.db"

def inicializar_bd():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # ----------------- TABLA DE USUARIOS -----------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            contrasena TEXT NOT NULL
        )
    """)

    # ----------------- TABLA DE SERVICIOS -----------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS servicios (
            id_servicio INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            descripcion TEXT NOT NULL,
            precio INTEGER NOT NULL,
            imagen TEXT
        )
    """)

    # ----------------- TABLA DE PEDIDOS -----------------
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
            id_pedido INTEGER PRIMARY KEY AUTOINCREMENT,
            id_usuario INTEGER NOT NULL,
            id_servicio INTEGER NOT NULL,
            fecha_pedido TEXT NOT NULL,
            estado TEXT DEFAULT 'Pendiente',
            FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario),
            FOREIGN KEY (id_servicio) REFERENCES servicios(id_servicio)
        )
    """)

    # ----------------- USUARIO INICIAL -----------------
    cursor.execute("""
        INSERT OR IGNORE INTO usuarios (id_usuario, nombre, email, contrasena)
        VALUES (1, 'Carla Gómez', 'carla@photo.com', '12345')
    """)

    # ----------------- SERVICIOS INICIALES -----------------
    servicios_iniciales = [
        ("Sesión y fiesta de 15 años", "Fotos digitales", 600000, "https://cdn.pixabay.com/photo/2017/06/23/12/43/girl-2436545_1280.jpg"),
        ("Sesión infantil", "Fotos de bebés y niños", 500000, "https://cdn.pixabay.com/photo/2016/03/27/19/07/baby-1286110_1280.jpg"),
        ("Graduación", "10 alumnos", 1000000, "https://cdn.pixabay.com/photo/2016/11/29/02/50/adult-1867489_1280.jpg"),
        ("Boda y pre boda", "Fotos completas", 1200000, "https://cdn.pixabay.com/photo/2016/11/21/15/47/bride-1846171_1280.jpg"),
        ("Sesión de fotos", "Fotos individuales", 350000, "https://cdn.pixabay.com/photo/2017/07/31/11/21/camera-2559883_1280.jpg"),
        ("Cumpleaños", "Fotos digitales + 5 impresas", 350000, "https://cdn.pixabay.com/photo/2017/08/07/15/56/birthday-2604615_1280.jpg")
    ]

    for s in servicios_iniciales:
        cursor.execute("""
            INSERT OR IGNORE INTO servicios (nombre, descripcion, precio, imagen) 
            VALUES (?, ?, ?, ?)
        """, s)

    conn.commit()
    conn.close()
