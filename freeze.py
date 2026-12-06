from flask_frozen import Freezer
from server import app

app.config["FREEZER_DESTINATION"] = "docs"
app.config["FREEZER_RELATIVE_URLS"] = True  # necessary for GitHub Pages

freezer = Freezer(app)

if __name__ == "__main__":
    freezer.freeze()