# # # from .dbmodels import db
# # # class User(db.Model):
# # #     __tablename__ = 'user'
    
# # #     id = db.Column(db.Integer, primary_key=True)
# # #     username = db.Column(db.String(255), nullable=False)
# # #     email = db.Column(db.String(255), nullable=False)
# # #     user_role = db.Column(db.String(255), nullable=False)
# # #     password = db.Column(db.Text, nullable=False)
# # #     contact = db.Column(db.Integer, nullable=False)
# # #     image = db.Column(db.String(255), nullable=True)
# # #     description = db.Column(db.Text, nullable=True)
# # #     location = db.Column(db.String(255), nullable=True)

# # #     properties = db.relationship('Property', backref='owner', lazy=True)
# # #     # maintenances = db.relationship('Maintenance', backref='user', lazy=True)
# # #     leaseagreements = db.relationship('LeaseAgreement', backref='user', lazy=True)
# # #     payments = db.relationship('Payments', backref='user', lazy=True)

# # #     def _repr_(self):
# # #         return f'<User {self.username}>'


# # from .dbmodels import db

# # class User(db.Model):
# #     __tablename__ = 'user'
    
# #     id = db.Column(db.Integer, primary_key=True)
# #     username = db.Column(db.String(255), nullable=False)
# #     email = db.Column(db.String(255), nullable=False)
# #     user_role = db.Column(db.String(255), nullable=False)
# #     password = db.Column(db.Text, nullable=False)
# #     contact = db.Column(db.Integer, nullable=False)
# #     image = db.Column(db.String(255), nullable=True)
# #     description = db.Column(db.Text, nullable=True)
# #     location = db.Column(db.String(255), nullable=True)

# #     properties = db.relationship('Property', backref='owner', lazy=True)
# #     # maintenances = db.relationship('Maintenance', backref='user', lazy=True)
# #     leaseagreements = db.relationship('LeaseAgreement', backref='user', lazy=True)
# #     payments = db.relationship('Payments', backref='user', lazy=True)

# #     def __repr__(self):
# #         return f'<User {self.username}>'
# from .dbmodels import db

# class User(db.Model):
#     __tablename__ = 'user'
    
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(255), nullable=False)
#     email = db.Column(db.String(255), nullable=False)
#     user_role = db.Column(db.String(255), nullable=False)
#     password = db.Column(db.Text, nullable=False)
#     contact = db.Column(db.Integer, nullable=False)
#     image = db.Column(db.String(255), nullable=True)
#     description = db.Column(db.Text, nullable=True)
#     location = db.Column(db.String(255), nullable=True)

#     properties = db.relationship('Property', backref='owner', lazy=True)
#     leaseagreements = db.relationship('LeaseAgreement', backref='user', lazy=True)
#     payments = db.relationship('Payments', backref='user', lazy=True)

#     def __repr__(self):
#         return f'<User {self.username}>'

from .dbmodels import db

class User(db.Model):
    __tablename__ = 'user'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    user_role = db.Column(db.String(255), nullable=False)
    password = db.Column(db.Text, nullable=False)
    contact = db.Column(db.Integer, nullable=False)
    image = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(20), default='active')  # Default status is 'active'

    properties = db.relationship('Property', backref='owner', lazy=True)
    leaseagreements = db.relationship('LeaseAgreement', backref='user', lazy=True)
    payments = db.relationship('Payments', backref='user', lazy=True)

    def __repr__(self):
        return f'<User ({self.username}, {self.email}, {self.user_role}>'
