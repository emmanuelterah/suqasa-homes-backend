# from flask import Flask
# from flask_sqlalchemy import SQLAlchemy
# from flask_migrate import Migrate
# from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments

# app = Flask(__name__)
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///property.db'  
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# db.init_app(app)
# migrate = Migrate(app, db)

# @app.route('/')
# def home():
#     return "Welcome to the property management system!"

# if __name__ == '__main__':
#     app.run(port=5555, debug=True)

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///property.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/')
def home():
    return "Welcome to the property management system!"

if __name__ == '__main__':
    app.run(port=5555, debug=True)
