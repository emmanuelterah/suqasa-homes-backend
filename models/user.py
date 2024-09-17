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

# from .dbmodels import db

# class User(db.Model):
#     __tablename__ = 'user'
    
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(255), nullable=False)
#     email = db.Column(db.String(255), nullable=False)
#     user_role = db.Column(db.String(255), nullable=False)
#     password = db.Column(db.Text, nullable=False)
#     contact = db.Column(db.Integer, nullable=False)
#     image = db.Column(db.String(255), nullable=False)
#     description = db.Column(db.Text, nullable=False)
#     location = db.Column(db.String(255), nullable=False)
#     status = db.Column(db.String(20), default='active')  # Default status is 'active'

#     properties = db.relationship('Property', backref='owner', lazy=True)
#     leaseagreements = db.relationship('LeaseAgreement', backref='user', lazy=True)
#     payments = db.relationship('Payments', backref='user', lazy=True)

#     def __repr__(self):
#         return f'<User ({self.username}, {self.email}, {self.user_role}>'
from .dbmodels import db
from flask import make_response,jsonify
from sqlalchemy_serializer import SerializerMixin
class User(db.Model,SerializerMixin):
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

    properties = db.relationship('Property', back_populates='user', foreign_keys="Property.landlord_id ")
    leaseagreements = db.relationship('LeaseAgreement', back_populates='tenant',foreign_keys="LeaseAgreement.tenant_id")
    payments = db.relationship('Payments', back_populates='tenant', lazy=True)
    serialize_rules=("-properties.user","-leaseagreements.tenant","-payments.tenant")
    def __repr__(self):
        return f'<User ({self.username}, {self.email}, {self.user_role}>'
    
    def to_dict(self):
        return {
            "id":self.id,
            "username":self.username,
            "user_role":self.user_role,
            "contact":self.contact,
            "image":self.image,
            "description":self.description,
           "properties":[{"name":my_property.description,"bedrooms":my_property.bedrooms,"price":my_property.price} for my_property in self.properties],
           "leaseagreements":[{"rentamount":leaseagreement.rentamount,"startdate":leaseagreement.startdate,"enddate":leaseagreement.enddate} for leaseagreement in self.leaseagreements],
           "Payments":[{"Title":payment.title,"paymentamount":payment.paymentamount,"payment_date":payment.payment_date} for payment in self.payments]
        }
    # Properties,lease_agreements,payments
    def add_propperty(self,new_property):
        try:
            self.properties.append(new_property)
            db.session.commit()
            return make_response(jsonify({"Message":"property added successfully"}),201)
        
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
    
    def delete_propperty(self,new_property):
        try:
            self.properties.remove(new_property)
            db.session.commit()
            return make_response(jsonify({"Message":"property deleted successfully"}),200)
        
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
        
    def add_lease_agreement(self,new_lease_agreement):
        try:
            self.leaseagreements.append(new_lease_agreement)
            db.session.commit()
            return make_response(jsonify({"Message":"Lease_agreement added successfully"}),201)
        
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
        
    def delete_lease_agreement(self,new_lease_agreement):
        try:
            self.leaseagreements.remove(new_lease_agreement)
            db.session.commit()
            return make_response(jsonify({"Message":"Lease_agreement added successfully"}),201)
        
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
    
    def add_payment(self,new_payment):
        try:
            self.payments.append(new_payment)
            db.session.commit()
            return make_response(jsonify({"Message":"Payment added successfully"}),201)
        
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
    
    def delete_payment(self,new_payment):
        try:
            self.payments.remove (new_payment)
            db.session.commit()
            return make_response(jsonify({"Message":"Payment deleted successfully"}),201)
        
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
