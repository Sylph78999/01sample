from flask import Flask, render_template
from flask_cors import CORS
from backend.models import init_db
from backend.api.feeder_routes import feeder_bp

app = Flask(__name__, 
            template_folder='frontend/templates',
            static_folder='frontend/static')
CORS(app)

app.register_blueprint(feeder_bp)

@app.route("/")
def home():
    return "Smart Feeder Backend is running successfully!"

@app.route("/test")
def test_form():
    return render_template('test_form.html')

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8080, debug=True)
