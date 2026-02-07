from flask import Flask
from flask_cors import CORS
from routes.first_year import first_year_bp
from routes.other_years import other_year_bp

app = Flask(__name__)

# ✅ ENABLE CORS FOR FRONTEND
CORS(app)

app.register_blueprint(first_year_bp)
app.register_blueprint(other_year_bp)

@app.route("/")
def home():
    return {"message": "CPIS Backend Running"}

if __name__ == "__main__":
    app.run(debug=True)
