from .dbmodels import db
class Maintenance(db.Model):
    __tablename__ = 'maintenance'
    
    id = db.Column(db.Integer, primary_key=True)
    property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
    request_date = db.Column(db.DateTime, nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(255), nullable=False)
    # user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    # staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    
    property = db.relationship("Property", back_populates="maintenance")


    def _repr_(self):
        return f'<Maintenance {self.description}>'