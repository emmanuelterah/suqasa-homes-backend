from .dbmodels import db

class Payments(db.Model):
    _tablename_ = 'payments'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    paymentamount = db.Column(db.Float, nullable=False)
    payment_date = db.Column(db.DateTime, nullable=False)
    payment_id = db.Column(db.Integer, nullable=False)
    leaseagreement_id = db.Column(db.Integer, db.ForeignKey('leaseagreements.id'), nullable=False)
    paymentmethod = db.Column(db.Integer, nullable=False)
    property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)

    def _repr_(self):
        return f'<Payments {self.title}>'