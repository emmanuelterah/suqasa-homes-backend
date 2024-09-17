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
# from .dbmodels import db
# from sqlalchemy_serializer import SerializerMixin
# class LeaseAgreement(db.Model,SerializerMixin):
#     __tablename__ = 'leaseagreements'
    
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(255), nullable=False)
#     role = db.Column(db.String(255), nullable=False)
#     startdate = db.Column(db.DateTime, nullable=False)
#     enddate = db.Column(db.DateTime, nullable=False)
#     tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
#     rentamount = db.Column(db.Float, nullable=False)
#     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

#     tenant = db.relationship('User',back_populates="leaseagreements", foreign_keys=[tenant_id])
#     property = db.relationship('Property',back_populates="leaseagreements", foreign_keys=[property_id])
#     serialize_rules=("-tenant.leaseagreements,","-property.lease_agreements")     
#     def __repr__(self):
#         return f'<LeaseAgreement {self.username}>'
from .dbmodels import db
from sqlalchemy_serializer import SerializerMixin
from flask import make_response,jsonify
class LeaseAgreement(db.Model, SerializerMixin):
    __tablename__ = 'leaseagreements'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(255), nullable=False)
    startdate = db.Column(db.DateTime, nullable=False)
    enddate = db.Column(db.DateTime, nullable=False)
    tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    rentamount = db.Column(db.Float, nullable=False)
    property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

    payments=db.relationship("Payments",back_populates="leaseagreement")
    tenant = db.relationship('User', back_populates='leaseagreements',foreign_keys=[tenant_id])
    property = db.relationship('Property', back_populates='leaseagreements',foreign_keys=[property_id])
    
    # serialize_rules = ("-tenant.leaseagreements", "-property.leaseagreements")

    def __repr__(self):
        return f'<LeaseAgreement {self.username}>'
    
    def to_dict(self):
       return  {
            "id":self.id,
            "username":self.username,
            "role":self.role,
            "startdate":self.startdate,
            "enddate":self.enddate,
            "rentamount":self.rentamount,    
           "Tenant":[{"Username":self.tenant.username,"Email":self.tenant.email,"location":self.tenant.location,"contact":self.tenant.contact,"image":self.tenant.image} if self.tenant else None ],
            "Payments":[{"Title":payment.title,"paymentamount":payment.paymentamount,"payment_date":payment.payment_date} for payment in self.payments if self.payments],
             "Property":[{"Bedrooms":self.property.bedrooms,"contact":self.property.contact,"image":self.property.image,"description":self.property.description,"size":self.property.size} if self.property else None]
        }
        # Payments,tenants,property
    
    def add_payment(self,new_payment):
        try:
            self.payments.append(new_payment)
            db.session.commit()
            return make_response(jsonify({"Message":"Payment added successfully"}),201)
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}),500)
        
    def delete_payment(self,payment):
        try:
            self.payments.remove(payment)
            db.session.commit()
            return make_response(jsonify({"Message":"Payment deleted successfully"}),200)
        except Exception as exc:
            db.session.rollback()
            return make_response(jsonify({"Error":str(exc)}))
