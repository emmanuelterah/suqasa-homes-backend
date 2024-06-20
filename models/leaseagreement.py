
from .dbmodels import db

class LeaseAgreement(db.Model):
    __tablename__ = 'leaseagreements'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(255), nullable=False)
    startdate = db.Column(db.DateTime, nullable=False)
    enddate = db.Column(db.DateTime, nullable=False)
    tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    rentamount = db.Column(db.Float, nullable=False)
    property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
    payment_id = db.Column(db.Integer, db.ForeignKey('payments.id'), nullable=True)

    # tenant = db.relationship('User', foreign_keys=[tenant_id])
    tenant = db.relationship('User', back_populates='leaseagreements', overlaps="user, leaseagreements")
    property = db.relationship('Property', back_populates='leaseagreements', overlaps="properties,property")
    payments = db.relationship('Payments', foreign_keys=[payment_id])
    
    def serialize(self):
        return {
            'id': self.id,
            'username': self.username,
            'role': self.role,
            'startdate': self.startdate.isoformat(),
            'enddate': self.enddate.isoformat(),
            'tenant_id': self.tenant_id,
            'rentamount': self.rentamount,
            'property_id': self.property_id,
            'payment_id': self.payment_id
        }

    def __repr__(self):
        return f'<LeaseAgreement {self.username}>'


