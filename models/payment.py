

from .dbmodels import db

class Payments(db.Model):
    __tablename__ = 'payments'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    tenant_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    amount = db.Column(db.Float, nullable=False,default=1)
    transaction_id = db.Column(db.String(255), nullable=True)
    status = db.Column(db.String(255), nullable=True)
    timestamp = db.Column(db.DateTime, default=db.func.current_timestamp())
    leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=False)
    paymentmethod = db.Column(db.Integer, nullable=False)
    property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

    # tenant = db.relationship('User', foreign_keys=[tenant_id])
    tenant = db.relationship('User', back_populates='payments', overlaps="user, payments")
    leaseagreement = db.relationship('LeaseAgreement', foreign_keys=[leaseagreement_id])
    property = db.relationship('Property', backref='payments', lazy=True, foreign_keys=[property_id])


    def __repr__(self):
        return f'<Payments {self.title}>'

