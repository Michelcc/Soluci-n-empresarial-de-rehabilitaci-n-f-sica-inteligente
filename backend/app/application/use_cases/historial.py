class HistorialUseCase:
    def __init__(self, session_repository):
        self.session_repository = session_repository

    def execute(self, usuario_id: int) -> list[dict]:
        return self.session_repository.get_history_by_user(usuario_id)
