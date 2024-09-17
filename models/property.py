# # # # # # # # from .dbmodels import db
# # # # # # # # class Property(db.Model):
# # # # # # # #     __tablename__ = 'property'
    
# # # # # # # #     id = db.Column(db.Integer, primary_key=True)
# # # # # # # #     maintenance_id = db.Column(db.Integer, db.ForeignKey('maintenance.id'), nullable=True)
# # # # # # # #     request_date = db.Column(db.Time, nullable=False)
# # # # # # # #     landlord_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # # # # # #     description = db.Column(db.Text, nullable=False)
# # # # # # # #     status = db.Column(db.String(255), nullable=False)
# # # # # # # #     bedrooms = db.Column(db.String(255), nullable=False)
# # # # # # # #     price = db.Column(db.Integer, nullable=False)
# # # # # # # #     image = db.Column(db.String(255), nullable=True)
# # # # # # # #     size = db.Column(db.Integer, nullable=False)
# # # # # # # #     location = db.Column(db.String(255), nullable=False)
# # # # # # # #     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=True)
# # # # # # # #     contact = db.Column(db.Integer, nullable=False)

# # # # # # # #     maintenances = db.relationship('Maintenance', backref='property', lazy=True)
# # # # # # # #     leaseagreements = db.relationship('LeaseAgreement', backref='property', lazy=True)
# # # # # # # #     payments = db.relationship('Payments', backref='property', lazy=True)
# # # # # # # #     landlord = db.relationship("User", foreign_keys=[landlord_id])

# # # # # # # #     def _repr_(self):
# # # # # # # #         return f'<Property {self.description}>'

# # # # # # # from .dbmodels import db

# # # # # # # class Property(db.Model):
# # # # # # #     __tablename__ = 'property'
    
# # # # # # #     id = db.Column(db.Integer, primary_key=True)
# # # # # # #     maintenance_id = db.Column(db.Integer, db.ForeignKey('maintenance.id'), nullable=True)
# # # # # # #     request_date = db.Column(db.Time, nullable=False)
# # # # # # #     landlord_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # # # # #     description = db.Column(db.Text, nullable=False)
# # # # # # #     status = db.Column(db.String(255), nullable=False)
# # # # # # #     bedrooms = db.Column(db.String(255), nullable=False)
# # # # # # #     price = db.Column(db.Integer, nullable=False)
# # # # # # #     image = db.Column(db.String(255), nullable=True)
# # # # # # #     size = db.Column(db.Integer, nullable=False)
# # # # # # #     location = db.Column(db.String(255), nullable=False)
# # # # # # #     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=True)
# # # # # # #     contact = db.Column(db.Integer, nullable=False)

# # # # # # #     maintenances = db.relationship('Maintenance', backref='property', lazy=True)
# # # # # # #     leaseagreements = db.relationship('LeaseAgreement', backref='property', lazy=True)
# # # # # # #     payments = db.relationship('Payments', backref='property', lazy=True)
# # # # # # #     landlord = db.relationship("User", foreign_keys=[landlord_id])

# # # # # # #     def __repr__(self):
# # # # # # #         return f'<Property {self.description}>'

# # # # # # from .dbmodels import db

# # # # # # class Property(db.Model):
# # # # # #     __tablename__ = 'property'
    
# # # # # #     id = db.Column(db.Integer, primary_key=True)
# # # # # #     maintenance_id = db.Column(db.Integer, db.ForeignKey('maintenance.id'), nullable=True)
# # # # # #     request_date = db.Column(db.Time, nullable=False)
# # # # # #     landlord_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # # # #     description = db.Column(db.Text, nullable=False)
# # # # # #     status = db.Column(db.String(255), nullable=False)
# # # # # #     bedrooms = db.Column(db.String(255), nullable=False)
# # # # # #     price = db.Column(db.Integer, nullable=False)
# # # # # #     image = db.Column(db.String(255), nullable=True)
# # # # # #     size = db.Column(db.Integer, nullable=False)
# # # # # #     location = db.Column(db.String(255), nullable=False)
# # # # # #     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=True)
# # # # # #     contact = db.Column(db.Integer, nullable=False)

# # # # # #     maintenances = db.relationship('Maintenance', backref='property', lazy=True, foreign_keys=[maintenance_id])
# # # # # #     leaseagreements = db.relationship('LeaseAgreement', backref='property', lazy=True, foreign_keys=[leaseagreement_id])
# # # # # #     payments = db.relationship('Payments', backref='property', lazy=True, foreign_keys=[id])
# # # # # #     landlord = db.relationship("User", foreign_keys=[landlord_id])

# # # # # #     def __repr__(self):
# # # # # #         return f'<Property {self.description}>'


# # # # # from .dbmodels import db

# # # # # class Property(db.Model):
# # # # #     __tablename__ = 'property'
    
# # # # #     id = db.Column(db.Integer, primary_key=True)
# # # # #     maintenance_id = db.Column(db.Integer, db.ForeignKey('maintenance.id'), nullable=True)
# # # # #     request_date = db.Column(db.Time, nullable=False)
# # # # #     landlord_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # # #     description = db.Column(db.Text, nullable=False)
# # # # #     status = db.Column(db.String(255), nullable=False)
# # # # #     bedrooms = db.Column(db.String(255), nullable=False)
# # # # #     price = db.Column(db.Integer, nullable=False)
# # # # #     image = db.Column(db.String(255), nullable=True)
# # # # #     size = db.Column(db.Integer, nullable=False)
# # # # #     location = db.Column(db.String(255), nullable=False)
# # # # #     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=True)
# # # # #     contact = db.Column(db.Integer, nullable=False)

# # # # #     maintenances = db.relationship('Maintenance', backref='associated_property', lazy=True, foreign_keys=[maintenance_id])
# # # # #     leaseagreements = db.relationship('LeaseAgreement', backref='associated_property', lazy=True, foreign_keys=[leaseagreement_id])
# # # # #     payments = db.relationship('Payments', backref='associated_property', lazy=True, foreign_keys=[id])
# # # # #     landlord = db.relationship("User", foreign_keys=[landlord_id])

# # # # #     def __repr__(self):
# # # # #         return f'<Property {self.description}>'


# # # # from .dbmodels import db

# # # # class Property(db.Model):
# # # #     __tablename__ = 'property'
    
# # # #     id = db.Column(db.Integer, primary_key=True)
# # # #     maintenance_id = db.Column(db.Integer, db.ForeignKey('maintenance.id'), nullable=True)
# # # #     request_date = db.Column(db.Time, nullable=False)
# # # #     landlord_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # #     description = db.Column(db.Text, nullable=False)
# # # #     status = db.Column(db.String(255), nullable=False)
# # # #     bedrooms = db.Column(db.String(255), nullable=False)
# # # #     price = db.Column(db.Integer, nullable=False)
# # # #     image = db.Column(db.String(255), nullable=True)
# # # #     size = db.Column(db.Integer, nullable=False)
# # # #     location = db.Column(db.String(255), nullable=False)
# # # #     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=True)
# # # #     contact = db.Column(db.Integer, nullable=False)

# # # #     maintenances = db.relationship('Maintenance', back_populates='property')
# # # #     leaseagreements = db.relationship('LeaseAgreement', back_populates='property')
# # # #     payments = db.relationship('Payments', back_populates='property')
# # # #     landlord = db.relationship('User', foreign_keys=[landlord_id])

# # # #     def __repr__(self):
# # # #         return f'<Property {self.description}>'


# # # from .dbmodels import db

# # # class Property(db.Model):
# # #     __tablename__ = 'property'
    
# # #     id = db.Column(db.Integer, primary_key=True)
# # #     landlord_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # #     description = db.Column(db.Text, nullable=False)
# # #     status = db.Column(db.String(255), nullable=False)
# # #     bedrooms = db.Column(db.String(255), nullable=False)
# # #     price = db.Column(db.Integer, nullable=False)
# # #     image = db.Column(db.String(255), nullable=True)
# # #     size = db.Column(db.Integer, nullable=False)
# # #     location = db.Column(db.String(255), nullable=False)
# # #     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=True)
# # #     contact = db.Column(db.Integer, nullable=False)

# # #     maintenances = db.relationship('Maintenance', back_populates='property', foreign_keys='Maintenance.property_id')
# # #     leaseagreements = db.relationship('LeaseAgreement', back_populates='property')
# # #     payments = db.relationship('Payments', back_populates='property')
# # #     landlord = db.relationship('User', foreign_keys=[landlord_id])

# # #     def __repr__(self):
# # #         return f'<Property {self.description}>'


# # from .dbmodels import db

# # class Property(db.Model):
# #     __tablename__ = 'property'
    
# #     id = db.Column(db.Integer, primary_key=True)
# #     landlord_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# #     description = db.Column(db.Text, nullable=False)
# #     status = db.Column(db.String(255), nullable=False)
# #     bedrooms = db.Column(db.String(255), nullable=False)
# #     price = db.Column(db.Integer, nullable=False)
# #     image = db.Column(db.String(255), nullable=True)
# #     size = db.Column(db.Integer, nullable=False)
# #     location = db.Column(db.String(255), nullable=False)
# #     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=True)
# #     contact = db.Column(db.Integer, nullable=False)

# #     maintenances = db.relationship('Maintenance', back_populates='property', foreign_keys='Maintenance.property_id')
# #     landlord = db.relationship('User', foreign_keys=[landlord_id])

# #     def __repr__(self):
# #         return f'<Property {self.description}>'


# from .dbmodels import db

# class Property(db.Model):
#     __tablename__ = 'property'
    
#     id = db.Column(db.Integer, primary_key=True)
#     landlord_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
#     description = db.Column(db.Text, nullable=False)
#     status = db.Column(db.String(255), nullable=False)
#     bedrooms = db.Column(db.String(255), nullable=False)
#     price = db.Column(db.Integer, nullable=False)
#     image = db.Column(db.String(255), nullable=True)
#     size = db.Column(db.Integer, nullable=False)
#     location = db.Column(db.String(255), nullable=False)
#     contact = db.Column(db.Integer, nullable=False)

#     maintenances = db.relationship('Maintenance', back_populates='property', foreign_keys='Maintenance.property_id')

#     def __repr__(self):
#         return f'<Property {self.description}>'


from .dbmodels import db

# class Property(db.Model):
#     __tablename__ = 'property'
    
#     id = db.Column(db.Integer, primary_key=True)
#     landlord_id = db.Column(db.Integer, db.ForeignKey('user.id', name='fk_property_landlord_id'), nullable=False)
#     description = db.Column(db.Text, nullable=False)
#     status = db.Column(db.String(255), nullable=False)
#     bedrooms = db.Column(db.String(255), nullable=False)
#     price = db.Column(db.Integer, nullable=False)
#     image = db.Column(db.String(255), nullable=False)
#     size = db.Column(db.Integer, nullable=False)
#     location = db.Column(db.String(255), nullable=False)
#     contact = db.Column(db.Integer, nullable=False)

#     maintenances = db.relationship('Maintenance', back_populates='property', foreign_keys='Maintenance.property_id')

#     def __repr__(self):
#         return f'<Property {self.description}>'
from sqlalchemy_serializer import SerializerMixin
from flask import make_response,jsonify
class Property(db.Model,SerializerMixin):
    __tablename__ = 'property'
    
    id = db.Column(db.Integer, primary_key=True)
    landlord_id = db.Column(db.Integer, db.ForeignKey('user.id', name='fk_property_landlord_id', ondelete='CASCADE'))
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(255), nullable=False)
    bedrooms = db.Column(db.String(255), nullable=False)
    price = db.Column(db.Integer, nullable=False)
    image = db.Column(db.String(255), nullable=False)
    size = db.Column(db.Integer, nullable=False)
    location = db.Column(db.String(255), nullable=False)
    contact = db.Column(db.Integer, nullable=False)
    # user_id=db.Column(db.Integer, db.ForeignKey("user.id"))
    maintenances = db.relationship('Maintenance', back_populates='property', foreign_keys='Maintenance.property_id')
    user=db.relationship("User",back_populates="properties",foreign_keys=[landlord_id])
    leaseagreements=db.relationship("LeaseAgreement",back_populates="property")
    serialize_rules=("-maintenances.property","-user.properties","lease_agreements.property")
    
    def __repr__(self):
        return f'<Property {self.description}>'
    
    def to_dict(self):
        return {
            "id":self.id,
            "status":self.status,
            "bedrooms":self.bedrooms,
            "contact":self.contact,
            "image":self.image,
            "description":self.description,
            "size":self.size,
            "location":self.location,
           "Maintainances":[{"description":my_maintainance.description,"request_date":my_maintainance.request_date} for my_maintainance in self.maintenances],
           "User":[{"rentamount":self.user.username,"Email":self.user.email,"location":self.user.location} ],
           "Lease_agreements":[{"username":lease_agreement.username,"Role":lease_agreement.role,"startdate":lease_agreement.startdate,"enddate":lease_agreement.enddate,"rentamount":lease_agreement.rentamount} for lease_agreement in self.leaseagreements]
        }
    # Maintainances,lease_agreements
    # Function to add a maintainance
    def add_maintainance(self,new_maintainance):
        try:
            self.maintenances.append(new_maintainance)
            db.session.commit()
            return make_response(jsonify({"Message":"Maintainance added successfully"}),201)
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
        
    def delete_maintainance(self,maintainance):
        try:
            self.maintenances.remove(maintainance)
            db.session.commit()
            return make_response(jsonify({"Message":"Maintainance deleted successfully"}),200)
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}))
        
    def add_lease_agreement(self,new_lease_agreement):
        try:
            self.leaseagreements.append(new_lease_agreement)
            db.session.commit()
            return make_response(jsonify({"Message":"Lease_agreement  added successfully"}),201)
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
        
    def delete_lease_agreement(self,lease_agreement):
        try:
            self.leaseagreements.remove(lease_agreement)
            db.session.commit()
            return make_response(jsonify({"Message":"Maintainance deleted successfully"}),200)
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}))