from flask import Flask
from blueprints.sprint1_text import sprint1
import logging
logging.basicConfig(level=logging.DEBUG)

# from blueprints.sprint2_image import sprint2
# from blueprints.sprint3_voice import sprint3
# from blueprints.sprint4_video import sprint4

def create_app():
    app = Flask(__name__)
    
    # Register blueprints
    app.register_blueprint(sprint1, url_prefix="/text")
    # app.register_blueprint(sprint2, url_prefix="/image")
    # app.register_blueprint(sprint3, url_prefix="/voice")
    # app.register_blueprint(sprint4, url_prefix="/video")
    
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

