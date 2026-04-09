from __future__ import annotations

from app.config.database import get_connection
from app.domain.entities.ejercicio import Ejercicio
from app.domain.entities.sesion import Sesion
from app.domain.entities.usuario import Usuario


class MySQLRepository:
    def create_user(self, usuario: Usuario) -> Usuario:
        query = """
            INSERT INTO usuarios (nombre, email, password_hash, rol)
            VALUES (%s, %s, %s, %s)
        """
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                query,
                (usuario.nombre, usuario.email, usuario.password_hash, usuario.rol),
            )
            usuario.id = cursor.lastrowid
        return usuario

    def get_user_by_email(self, email: str) -> Usuario | None:
        query = """
            SELECT id, nombre, email, password_hash, rol, creado_en
            FROM usuarios
            WHERE email = %s
        """
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, (email,))
            row = cursor.fetchone()
        return Usuario(**row) if row else None

    def get_user_by_id(self, user_id: int) -> Usuario | None:
        query = """
            SELECT id, nombre, email, password_hash, rol, creado_en
            FROM usuarios
            WHERE id = %s
        """
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, (user_id,))
            row = cursor.fetchone()
        return Usuario(**row) if row else None

    def list_users(self) -> list[dict]:
        query = """
            SELECT id, nombre, email, rol, creado_en
            FROM usuarios
            ORDER BY creado_en DESC, id DESC
        """
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query)
            return cursor.fetchall()

    def list_exercises(self) -> list[Ejercicio]:
        query = """
            SELECT id, nombre, descripcion, zona_corporal, repeticiones_objetivo,
                   angulo_minimo, angulo_maximo
            FROM ejercicios
            ORDER BY id
        """
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query)
            rows = cursor.fetchall()
        return [Ejercicio(**row) for row in rows]

    def get_exercise_by_id(self, exercise_id: int) -> Ejercicio | None:
        query = """
            SELECT id, nombre, descripcion, zona_corporal, repeticiones_objetivo,
                   angulo_minimo, angulo_maximo
            FROM ejercicios
            WHERE id = %s
        """
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, (exercise_id,))
            row = cursor.fetchone()
        return Ejercicio(**row) if row else None

    def create_session(self, sesion: Sesion) -> Sesion:
        query = """
            INSERT INTO sesiones (usuario_id, ejercicio_id, estado, precision_promedio, feedback)
            VALUES (%s, %s, %s, %s, %s)
        """
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                query,
                (
                    sesion.usuario_id,
                    sesion.ejercicio_id,
                    sesion.estado,
                    sesion.precision_promedio,
                    sesion.feedback,
                ),
            )
            sesion.id = cursor.lastrowid
        return sesion

    def list_sessions(self) -> list[dict]:
        query = """
            SELECT s.id, s.usuario_id, s.ejercicio_id, s.estado, s.precision_promedio,
                   s.feedback, s.creado_en, u.nombre AS usuario, e.nombre AS ejercicio
            FROM sesiones s
            INNER JOIN usuarios u ON u.id = s.usuario_id
            INNER JOIN ejercicios e ON e.id = s.ejercicio_id
            ORDER BY s.creado_en DESC, s.id DESC
        """
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query)
            return cursor.fetchall()

    def get_session_by_id(self, session_id: int) -> dict | None:
        query = """
            SELECT s.id, s.usuario_id, s.ejercicio_id, s.estado, s.precision_promedio,
                   s.feedback, s.creado_en, u.nombre AS usuario, e.nombre AS ejercicio
            FROM sesiones s
            INNER JOIN usuarios u ON u.id = s.usuario_id
            INNER JOIN ejercicios e ON e.id = s.ejercicio_id
            WHERE s.id = %s
        """
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, (session_id,))
            return cursor.fetchone()

    def get_history_by_user(self, usuario_id: int) -> list[dict]:
        query = """
            SELECT s.id, s.estado, s.precision_promedio, s.feedback, s.creado_en,
                   e.nombre AS ejercicio
            FROM sesiones s
            INNER JOIN ejercicios e ON e.id = s.ejercicio_id
            WHERE s.usuario_id = %s
            ORDER BY s.creado_en DESC
        """
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(query, (usuario_id,))
            return cursor.fetchall()

    def get_dashboard_metrics(self) -> dict:
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)

            cursor.execute("SELECT COUNT(*) AS total FROM usuarios")
            usuarios = cursor.fetchone()["total"]

            cursor.execute("SELECT COUNT(*) AS total FROM ejercicios")
            ejercicios = cursor.fetchone()["total"]

            cursor.execute("SELECT COUNT(*) AS total FROM sesiones")
            sesiones = cursor.fetchone()["total"]

            cursor.execute(
                """
                SELECT COALESCE(ROUND(AVG(precision_promedio), 2), 0) AS promedio
                FROM sesiones
                """
            )
            precision_promedio = float(cursor.fetchone()["promedio"])

            cursor.execute(
                """
                SELECT COALESCE(ROUND(
                    SUM(CASE WHEN estado = 'completada' THEN 1 ELSE 0 END) * 100.0 /
                    NULLIF(COUNT(*), 0), 2
                ), 0) AS tasa
                FROM sesiones
                """
            )
            tasa_exito = float(cursor.fetchone()["tasa"])

            cursor.execute(
                """
                SELECT s.id, u.nombre AS usuario, e.nombre AS ejercicio,
                       s.estado, s.precision_promedio, s.creado_en
                FROM sesiones s
                INNER JOIN usuarios u ON u.id = s.usuario_id
                INNER JOIN ejercicios e ON e.id = s.ejercicio_id
                ORDER BY s.creado_en DESC, s.id DESC
                LIMIT 5
                """
            )
            sesiones_recientes = cursor.fetchall()

        return {
            "total_usuarios": usuarios,
            "total_ejercicios": ejercicios,
            "total_sesiones": sesiones,
            "precision_promedio": precision_promedio,
            "tasa_exito": tasa_exito,
            "sesiones_recientes": sesiones_recientes,
        }
