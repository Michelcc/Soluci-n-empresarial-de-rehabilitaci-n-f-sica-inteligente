from werkzeug.security import generate_password_hash

from app.domain.entities.usuario import Usuario


class RegistrarUsuarioUseCase:
    def __init__(self, user_repository):
        self.user_repository = user_repository

    def execute(self, nombre: str, email: str, password: str, rol: str = "paciente") -> Usuario:
        existente = self.user_repository.get_user_by_email(email)
        if existente:
            raise ValueError(
                "Ya existe una cuenta registrada con este correo. Usa otro email o inicia sesion."
            )

        usuario = Usuario(
            id=None,
            nombre=nombre,
            email=email,
            password_hash=generate_password_hash(password),
            rol=rol,
        )
        return self.user_repository.create_user(usuario)
