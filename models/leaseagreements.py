from .dbmodels import db
from sqlalchemy_serializer import SerializerMixin

class LeaseAgreement(db.Model):
    _tablename_ = 'leaseagreements'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(255), nullable=False)
    startdate = db.Column(db.DateTime, nullable=False)
    enddate = db.Column(db.DateTime, nullable=False)
    payment_id = db.Column(db.Integer, db.ForeignKey('payments.id'), nullable=True)
    rentamount = db.Column(db.Integer, nullable=False)
    property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

    payments = db.relationship('Payments', backref='leaseagreement', lazy=True)

    def _repr_(self):
        return f'<LeaseAgreement {self.username}>'
