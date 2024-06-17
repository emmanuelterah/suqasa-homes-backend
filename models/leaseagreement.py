# # # # from .dbmodels import db
# # # # from sqlalchemy_serializer import SerializerMixin

# # # # class LeaseAgreement(db.Model):
# # # #     __tablename__ = 'leaseagreements'
    
# # # #     id = db.Column(db.Integer, primary_key=True)
# # # #     username = db.Column(db.String(255), nullable=False)
# # # #     role = db.Column(db.String(255), nullable=False)
# # # #     startdate = db.Column(db.DateTime, nullable=False)
# # # #     enddate = db.Column(db.DateTime, nullable=False)
# # # #     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # #     payment_id = db.Column(db.Integer, db.ForeignKey('payments.id'), nullable=True)
# # # #     rentamount = db.Column(db.Integer, nullable=False)
# # # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

# # # #     payments = db.relationship('Payments', backref='leaseagreements', lazy=True)
# # # #     property = db.relationship("Property", back_populates="leaseagreements")
# # # #     tenant = db.relationship("User", foreign_keys=[tenant_id])


# # # #     def _repr_(self):
# # # #         return f'<LeaseAgreement {self.username}>'


# # # from .dbmodels import db
# # # from sqlalchemy_serializer import SerializerMixin

# # # class LeaseAgreement(db.Model, SerializerMixin):
# # #     __tablename__ = 'leaseagreements'
    
# # #     id = db.Column(db.Integer, primary_key=True)
# # #     username = db.Column(db.String(255), nullable=False)
# # #     role = db.Column(db.String(255), nullable=False)
# # #     startdate = db.Column(db.DateTime, nullable=False)
# # #     enddate = db.Column(db.DateTime, nullable=False)
# # #     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # #     payment_id = db.Column(db.Integer, db.ForeignKey('payments.id'), nullable=True)
# # #     rentamount = db.Column(db.Integer, nullable=False)
# # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

# # #     payments = db.relationship('Payments', backref='leaseagreements', lazy=True)
# # #     property = db.relationship("Property", back_populates="leaseagreements")
# # #     tenant = db.relationship("User", foreign_keys=[tenant_id])

# # #     def __repr__(self):
# # #         return f'<LeaseAgreement {self.username}>'


# # from .dbmodels import db
# # from sqlalchemy_serializer import SerializerMixin

# # class LeaseAgreement(db.Model):
# #     __tablename__ = 'leaseagreements'
    
# #     id = db.Column(db.Integer, primary_key=True)
# #     username = db.Column(db.String(255), nullable=False)
# #     role = db.Column(db.String(255), nullable=False)
# #     startdate = db.Column(db.DateTime, nullable=False)
# #     enddate = db.Column(db.DateTime, nullable=False)
# #     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# #     payment_id = db.Column(db.Integer, db.ForeignKey('payments.id'), nullable=True)
# #     rentamount = db.Column(db.Integer, nullable=False)
# #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

# #     payments = db.relationship('Payments', back_populates='leaseagreement')
# #     property = db.relationship('Property', back_populates='leaseagreements')
# #     tenant = db.relationship('User', foreign_keys=[tenant_id])

# #     def __repr__(self):
# #         return f'<LeaseAgreement {self.username}>'


# from .dbmodels import db

# class LeaseAgreement(db.Model):
#     __tablename__ = 'leaseagreements'
    
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(255), nullable=False)
#     role = db.Column(db.String(255), nullable=False)
#     startdate = db.Column(db.DateTime, nullable=False)
#     enddate = db.Column(db.DateTime, nullable=False)
#     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
#     payment_id = db.Column(db.Integer, db.ForeignKey('payments.id'), nullable=True)
#     rentamount = db.Column(db.Integer, nullable=False)
#     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

#     payments = db.relationship('Payments', back_populates='leaseagreement')
#     property = db.relationship('Property', back_populates='leaseagreements')
#     tenant = db.relationship('User', foreign_keys=[tenant_id])

#     def __repr__(self):
#         return f'<LeaseAgreement {self.username}>'

# from .dbmodels import db

# class LeaseAgreement(db.Model):
#     __tablename__ = 'leaseagreements'
    
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(255), nullable=False)
#     role = db.Column(db.String(255), nullable=False)
#     startdate = db.Column(db.DateTime, nullable=False)
#     enddate = db.Column(db.DateTime, nullable=False)
#     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
#     rentamount = db.Column(db.Float, nullable=False)
#     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

#     tenant = db.relationship('User', foreign_keys=[tenant_id])
#     property = db.relationship('Property', foreign_keys=[property_id])

#     def __repr__(self):
#         return f'<LeaseAgreement {self.username}>'
from .dbmodels import db
from sqlalchemy_serializer import SerializerMixin
class LeaseAgreement(db.Model,SerializerMixin):
    __tablename__ = 'leaseagreements'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(255), nullable=False)
    startdate = db.Column(db.DateTime, nullable=False)
    enddate = db.Column(db.DateTime, nullable=False)
    tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    rentamount = db.Column(db.Float, nullable=False)
    property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

    tenant = db.relationship('User', foreign_keys=[tenant_id])
    property = db.relationship('Property', foreign_keys=[property_id])

    def __repr__(self):
        return f'<LeaseAgreement {self.username}>'