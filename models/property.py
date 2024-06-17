
from .dbmodels import db

class Property(db.Model):
    __tablename__ = 'property'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    landlord_id = db.Column(db.Integer, db.ForeignKey('user.id', name='fk_property_landlord_id'), nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(255), nullable=False)
    bedrooms = db.Column(db.String(255), nullable=False)
    price = db.Column(db.Integer, nullable=False)
    size = db.Column(db.Integer, nullable=False)
    location = db.Column(db.String(255), nullable=False)
    contact = db.Column(db.Integer, nullable=False)
    longitude = db.Column(db.Float, nullable=True)
    latitude = db.Column(db.Float, nullable=True)
    discount = db.Column(db.Float, nullable=True, default=0.0)

    maintenances = db.relationship('Maintenance', back_populates='property', foreign_keys='Maintenance.property_id')
    # payments = db.relationship('Payments', backref='properties', lazy=True, foreign_keys='Payments.property_id')
    landlord = db.relationship('User', back_populates='properties')
    leaseagreements = db.relationship('LeaseAgreement', back_populates='property', overlaps="properties,property", lazy=True, foreign_keys='LeaseAgreement.property_id')
    images = db.relationship('PropertyImage', back_populates='property', cascade='all, delete-orphan')

class PropertyImage(db.Model):
    __tablename__ = 'property_images'
    
    id = db.Column(db.Integer, primary_key=True)
    property_id = db.Column(db.Integer, db.ForeignKey('property.id', name='fk_property_images_property_id'), nullable=False)
    image_url = db.Column(db.String(255), nullable=False)
    is_main = db.Column(db.Boolean, default=False)
    
    property = db.relationship('Property', back_populates='images')
