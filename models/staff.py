# # # # from .dbmodels import db

# # # # class Staff(db.Model):
# # # #     __tablename__ = 'staff'
    
# # # #     id = db.Column(db.Integer, primary_key=True)
# # # #     name = db.Column(db.String(255), nullable=False)
# # # #     contact = db.Column(db.Integer, nullable=False)
# # # #     occupation = db.Column(db.String(255), nullable=False)
# # # #     maintenance_id = db.Column(db.Integer, nullable=False)

# # # #     maintenances = db.relationship('Maintenance', backref='staff', lazy=True)

# # # #     def _repr_(self):
# # # #         return f'<Staff {self.name}>'


# # # from .dbmodels import db

# # # class Staff(db.Model):
# # #     __tablename__ = 'staff'
    
# # #     id = db.Column(db.Integer, primary_key=True)
# # #     name = db.Column(db.String(255), nullable=False)
# # #     contact = db.Column(db.Integer, nullable=False)
# # #     occupation = db.Column(db.String(255), nullable=False)
# # #     maintenance_id = db.Column(db.Integer, nullable=False)

# # #     maintenances = db.relationship('Maintenance', backref='staff', lazy=True)

# # #     def __repr__(self):
# # #         return f'<Staff {self.name}>'

# # from .dbmodels import db

# # class Staff(db.Model):
# #     __tablename__ = 'staff'
    
# #     id = db.Column(db.Integer, primary_key=True)
# #     name = db.Column(db.String(255), nullable=False)
# #     contact = db.Column(db.Integer, nullable=False)
# #     occupation = db.Column(db.String(255), nullable=False)
# #     maintenance_id = db.Column(db.Integer, nullable=False)

# #     maintenances = db.relationship('Maintenance', backref='staff', lazy=True)

# #     def __repr__(self):
# #         return f'<Staff {self.name}>'

# from .dbmodels import db

# class Staff(db.Model):
#     __tablename__ = 'staff'
    
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(255), nullable=False)
#     role = db.Column(db.String(255), nullable=False)
#     contact = db.Column(db.Integer, nullable=False)
    
#     maintenances = db.relationship('Maintenance', back_populates='staff')  # Add this line for the relationship

#     def __repr__(self):
#         return f'<Staff {self.name}>'


# from .dbmodels import db

# class Staff(db.Model):
#     __tablename__ = 'staff'
    
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(255), nullable=False)
#     role = db.Column(db.String(255), nullable=False)
#     contact = db.Column(db.Integer, nullable=False)
    
#     maintenances = db.relationship('Maintenance', back_populates='staff')  # Add this line for the relationship

#     def __repr__(self):
#         return f'<Staff {self.name}>'
from .dbmodels import db
from flask import make_response,jsonify
from sqlalchemy_serializer import SerializerMixin
class Staff(db.Model,SerializerMixin):
    __tablename__ = 'staff'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(255), nullable=False)
    contact = db.Column(db.Integer, nullable=False)
    maintenances = db.relationship('Maintenance', back_populates='staff')  # Add this line for the relationship
    serialize_rules=("-maintenances.staff")

    def __repr__(self):
        return f'<Staff {self.name}>'

    def to_dict(self):
        return{
            "id":self.id,
            "name":self.name ,
            "role":self.role,
            "contact":self.contact ,
            "maintances":[{"request_date":my_maintaince.request_date,"description":my_maintaince.description } for my_maintaince in self.maintenances]
                      
        }
    
    def add_maintainance(self,maintainance):
        try:
            self.maintenances.append(maintainance)
            db.session.commit()
            return make_response(jsonify({"Message":"Maintainance added successfully"}),201)
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
        


    # Function to delete a maintainance
    def delete_maintainance(self,maitainance):
        try:
            self.maintenances.remove(maitainance)
            db.session.commit()
            return make_response(jsonify({"Message":"Maintainance deleted successfully"}),200)
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
