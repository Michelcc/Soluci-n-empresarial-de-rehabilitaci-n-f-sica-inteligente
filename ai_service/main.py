from flask import Flask, render_template_string

from ai_service.api.ai_controller import ai_blueprint


def create_app() -> Flask:
    app = Flask(__name__)
    app.register_blueprint(ai_blueprint, url_prefix="/api/ai")

    @app.get("/")
    def index():
        return render_template_string(
            """
            <!doctype html>
            <html lang="es">
            <head>
                <meta charset="utf-8">
                <meta name="viewport" content="width=device-width, initial-scale=1">
                <title>AI Service</title>
                <style>
                    body { font-family: Arial, sans-serif; background: #f7f2ea; color: #1b2a36; padding: 40px; }
                    .panel { max-width: 760px; margin: 0 auto; background: white; border-radius: 20px; padding: 28px; box-shadow: 0 18px 50px rgba(0,0,0,0.08); }
                    code { background: #f0f3f6; padding: 3px 6px; border-radius: 8px; }
                </style>
            </head>
            <body>
                <div class="panel">
                    <h1>AI Service de Rehabilitacion</h1>
                    <p>Servicio independiente para vision artificial, analisis postural y retroalimentacion del ejercicio.</p>
                    <p>Endpoints disponibles:</p>
                    <ul>
                        <li><code>GET /api/ai/health</code></li>
                        <li><code>GET /api/ai/capture/status</code></li>
                        <li><code>POST /api/ai/analyze</code></li>
                    </ul>
                </div>
            </body>
            </html>
            """
        )

    return app


app = create_app()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=True)
