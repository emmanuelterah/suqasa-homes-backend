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

class Property(db.Model):
    __tablename__ = 'property'
    
    id = db.Column(db.Integer, primary_key=True)
    landlord_id = db.Column(db.Integer, db.ForeignKey('user.id', name='fk_property_landlord_id'), nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(255), nullable=False)
    bedrooms = db.Column(db.String(255), nullable=False)
    price = db.Column(db.Integer, nullable=False)
    image = db.Column(db.String(255), nullable=False)
    size = db.Column(db.Integer, nullable=False)
    location = db.Column(db.String(255), nullable=False)
    contact = db.Column(db.Integer, nullable=False)

    maintenances = db.relationship('Maintenance', back_populates='property', foreign_keys='Maintenance.property_id')

    def __repr__(self):
        return f'<Property {self.description}>'
