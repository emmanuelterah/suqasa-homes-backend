# # # # from .dbmodels import db

# # # # class Payments(db.Model):
# # # #     __tablename__ = 'payments'
    
# # # #     id = db.Column(db.Integer, primary_key=True)
# # # #     title = db.Column(db.String(255), nullable=False)
# # # #     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # #     paymentamount = db.Column(db.Float, nullable=False)
# # # #     payment_date = db.Column(db.DateTime, nullable=False)
# # # #     payment_id = db.Column(db.Integer, nullable=False)
# # # #     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=False)
# # # #     paymentmethod = db.Column(db.Integer, nullable=False)
# # # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
    
# # # #     tenant = db.relationship("User", foreign_keys=[tenant_id])
# # # #     leaseagreement = db.relationship("LeaseAgreement", back_populates="payments")

# # # #     def _repr_(self):
# # # #         return f'<Payments {self.title}>'

# # # from .dbmodels import db

# # # class Payments(db.Model):
# # #     __tablename__ = 'payments'
    
# # #     id = db.Column(db.Integer, primary_key=True)
# # #     title = db.Column(db.String(255), nullable=False)
# # #     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # #     paymentamount = db.Column(db.Float, nullable=False)
# # #     payment_date = db.Column(db.DateTime, nullable=False)
# # #     payment_id = db.Column(db.Integer, nullable=False)
# # #     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=False)
# # #     paymentmethod = db.Column(db.Integer, nullable=False)
# # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
    
# # #     tenant = db.relationship("User", foreign_keys=[tenant_id])
# # #     leaseagreement = db.relationship("LeaseAgreement", back_populates="payments")

# # #     def __repr__(self):
# # #         return f'<Payments {self.title}>'


# # from .dbmodels import db

# # class Payments(db.Model):
# #     __tablename__ = 'payments'
    
# #     id = db.Column(db.Integer, primary_key=True)
# #     title = db.Column(db.String(255), nullable=False)
# #     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# #     paymentamount = db.Column(db.Float, nullable=False)
# #     payment_date = db.Column(db.DateTime, nullable=False)
# #     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=False)
# #     paymentmethod = db.Column(db.Integer, nullable=False)
# #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
    
# #     tenant = db.relationship('User', foreign_keys=[tenant_id])
# #     leaseagreement = db.relationship('LeaseAgreement', back_populates='payments')
# #     property = db.relationship('Property', back_populates='payments')

# #     def __repr__(self):
# #         return f'<Payments {self.title}>'


# from .dbmodels import db

# class Payments(db.Model):
#     __tablename__ = 'payments'
    
#     id = db.Column(db.Integer, primary_key=True)
#     title = db.Column(db.String(255), nullable=False)
#     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
#     paymentamount = db.Column(db.Float, nullable=False)
#     payment_date = db.Column(db.DateTime, nullable=False)
#     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=False)
#     paymentmethod = db.Column(db.Integer, nullable=False)
#     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
    
#     tenant = db.relationship('User', foreign_keys=[tenant_id])
#     leaseagreement = db.relationship('LeaseAgreement', back_populates='payments')
#     property = db.relationship('Property', back_populates='payments')

#     def __repr__(self):
#         return f'<Payments {self.title}>'


from .dbmodels import db

# class Payments(db.Model):
#     __tablename__ = 'payments'
    
#     id = db.Column(db.Integer, primary_key=True)
#     title = db.Column(db.String(255), nullable=False)
#     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
#     paymentamount = db.Column(db.Float, nullable=False)
#     payment_date = db.Column(db.DateTime, nullable=False)
#     leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=False)
#     paymentmethod = db.Column(db.Integer, nullable=False)
#     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

#     tenant = db.relationship('User', foreign_keys=[tenant_id])
#     leaseagreement = db.relationship('LeaseAgreement', foreign_keys=[leaseagreement_id])
#     property = db.relationship('Property', foreign_keys=[property_id])

#     def __repr__(self):
#         return f'<Payments {self.title}>'
from sqlalchemy_serializer import SerializerMixin
class Payments(db.Model,SerializerMixin):
    __tablename__ = 'payments'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    paymentamount = db.Column(db.Float, nullable=False)
    payment_date = db.Column(db.DateTime, nullable=False)
    leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=False)
    paymentmethod = db.Column(db.Integer, nullable=False)
    property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

    tenant = db.relationship('User', foreign_keys=[tenant_id])
    leaseagreement = db.relationship('LeaseAgreement',back_populates="payments",foreign_keys=[leaseagreement_id])
    property = db.relationship('Property', foreign_keys=[property_id])
    
    def __repr__(self):
        return f'<Payments {self.title}>'
    
    def to_dict(self):
        return {
          "id":self.id,
            "title":self.title,
            "paymentamount":self.paymentamount,
            "payment_date":self.payment_date,
            "paymentmethod":self.paymentmethod,
            "properties":[{"name":self.property.description,"bedrooms":self.property.bedrooms,"price":self.property.price} ],
           "leaseagreements":[{"rentamount":self.leaseagreement.rentamount,"startdate":self.leaseagreement.startdate,"enddate":self.leaseagreement.enddate} ],
           "tenants":[{"username":self.tenant.username,"email":self.tenant.email,"role":self.tenant.location} ]
        }
