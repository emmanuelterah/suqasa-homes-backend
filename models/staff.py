from .dbmodels import db

class Staff(db.Model):
    __tablename__ = 'staff'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    contact = db.Column(db.Integer, nullable=False)
    occupation = db.Column(db.String(255), nullable=False)
    maintenance_id = db.Column(db.Integer, nullable=False)

    maintenances = db.relationship('Maintenance', backref='staff', lazy=True)

    def _repr_(self):
        return f'<Staff {self.name}>'