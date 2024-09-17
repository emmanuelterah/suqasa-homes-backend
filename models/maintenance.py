# # # # # # # # # from .dbmodels import db
# # # # # # # # # class Maintenance(db.Model):
# # # # # # # # #     __tablename__ = 'maintenance'
    
# # # # # # # # #     id = db.Column(db.Integer, primary_key=True)
# # # # # # # # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
# # # # # # # # #     request_date = db.Column(db.DateTime, nullable=False)
# # # # # # # # #     description = db.Column(db.Text, nullable=False)
# # # # # # # # #     status = db.Column(db.String(255), nullable=False)
# # # # # # # # #     # user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # # # # # # #     # staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    
# # # # # # # # #     property = db.relationship("Property", back_populates="maintenance")


# # # # # # # # #     def _repr_(self):
# # # # # # # # #         return f'<Maintenance {self.description}>'


# # # # # # # # from .dbmodels import db

# # # # # # # # class Maintenance(db.Model):
# # # # # # # #     __tablename__ = 'maintenance'
    
# # # # # # # #     id = db.Column(db.Integer, primary_key=True)
# # # # # # # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
# # # # # # # #     request_date = db.Column(db.DateTime, nullable=False)
# # # # # # # #     description = db.Column(db.Text, nullable=False)
# # # # # # # #     status = db.Column(db.String(255), nullable=False)
# # # # # # # #     # user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # # # # # #     # staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    
# # # # # # # #     property = db.relationship("Property", back_populates="maintenance")

# # # # # # # #     def __repr__(self):
# # # # # # # #         return f'<Maintenance {self.description}>'

# # # # # # # from .dbmodels import db

# # # # # # # class Maintenance(db.Model):
# # # # # # #     __tablename__ = 'maintenance'
    
# # # # # # #     id = db.Column(db.Integer, primary_key=True)
# # # # # # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
# # # # # # #     request_date = db.Column(db.DateTime, nullable=False)
# # # # # # #     description = db.Column(db.Text, nullable=False)
# # # # # # #     status = db.Column(db.String(255), nullable=False)
# # # # # # #     # user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # # # # #     # staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    
# # # # # # #     property = db.relationship("Property", back_populates="maintenances", foreign_keys=[property_id])

# # # # # # #     def __repr__(self):
# # # # # # #         return f'<Maintenance {self.description}>'

# # # # # # from .dbmodels import db

# # # # # # class Maintenance(db.Model):
# # # # # #     __tablename__ = 'maintenance'
    
# # # # # #     id = db.Column(db.Integer, primary_key=True)
# # # # # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
# # # # # #     request_date = db.Column(db.DateTime, nullable=False)
# # # # # #     description = db.Column(db.Text, nullable=False)
# # # # # #     status = db.Column(db.String(255), nullable=False)
# # # # # #     # user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
# # # # # #     # staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=False)
    
# # # # # #     property = db.relationship("Property", back_populates="maintenances", foreign_keys=[property_id])

# # # # # #     def __repr__(self):
# # # # # #         return f'<Maintenance {self.description}>'



# # # # # from .dbmodels import db

# # # # # class Maintenance(db.Model):
# # # # #     __tablename__ = 'maintenance'
    
# # # # #     id = db.Column(db.Integer, primary_key=True)
# # # # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
# # # # #     request_date = db.Column(db.DateTime, nullable=False)
# # # # #     description = db.Column(db.Text, nullable=False)
# # # # #     status = db.Column(db.String(255), nullable=False)
    
# # # # #     property = db.relationship('Property', back_populates='maintenances')

# # # # #     def __repr__(self):
# # # # #         return f'<Maintenance {self.description}>'

# # # # from .dbmodels import db

# # # # class Maintenance(db.Model):
# # # #     __tablename__ = 'maintenance'
    
# # # #     id = db.Column(db.Integer, primary_key=True)
# # # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
# # # #     request_date = db.Column(db.DateTime, nullable=False)
# # # #     description = db.Column(db.Text, nullable=False)
# # # #     status = db.Column(db.String(255), nullable=False)
    
# # # #     property = db.relationship('Property', back_populates='maintenances', foreign_keys=[property_id])

# # # #     def __repr__(self):
# # # #         return f'<Maintenance {self.description}>'

# # # from .dbmodels import db

# # # class Maintenance(db.Model):
# # #     __tablename__ = 'maintenance'
    
# # #     id = db.Column(db.Integer, primary_key=True)
# # #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
# # #     request_date = db.Column(db.DateTime, nullable=False)
# # #     description = db.Column(db.Text, nullable=False)
# # #     status = db.Column(db.String(255), nullable=False)
    
# # #     property = db.relationship('Property', back_populates='maintenances', foreign_keys=[property_id])

# # #     def __repr__(self):
# # #         return f'<Maintenance {self.description}>'

# # from .dbmodels import db

# # class Maintenance(db.Model):
# #     __tablename__ = 'maintenance'
    
# #     id = db.Column(db.Integer, primary_key=True)
# #     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
# #     request_date = db.Column(db.DateTime, nullable=False)
# #     description = db.Column(db.Text, nullable=False)
# #     status = db.Column(db.String(255), nullable=False)
    
# #     property = db.relationship('Property', back_populates='maintenances', foreign_keys=[property_id])

# #     def __repr__(self):
# #         return f'<Maintenance {self.description}>'

# from .dbmodels import db

# class Maintenance(db.Model):
#     __tablename__ = 'maintenance'
    
#     id = db.Column(db.Integer, primary_key=True)
#     property_id = db.Column(db.Integer, db.ForeignKey('property.id'), nullable=False)
#     request_date = db.Column(db.DateTime, nullable=False)
#     description = db.Column(db.Text, nullable=False)
#     status = db.Column(db.String(255), nullable=False)
#     staff_id = db.Column(db.Integer, db.ForeignKey('staff.id'), nullable=True)  # Add this line for the foreign key

#     property = db.relationship('Property', back_populates='maintenances', foreign_keys=[property_id])
#     staff = db.relationship('Staff', back_populates='maintenances', foreign_keys=[staff_id])  # Add this line for the relationship

#     def __repr__(self):
#         return f'<Maintenance {self.description}>'

from .dbmodels import db

# class Maintenance(db.Model):
#     __tablename__ = 'maintenance'
    
#     id = db.Column(db.Integer, primary_key=True)
#     property_id = db.Column(db.Integer, db.ForeignKey('property.id', name='fk_maintenance_property_id'), nullable=False)
#     request_date = db.Column(db.DateTime, nullable=False)
#     description = db.Column(db.Text, nullable=False)
#     status = db.Column(db.String(255), nullable=False)
#     staff_id = db.Column(db.Integer, db.ForeignKey('staff.id', name='fk_maintenance_staff_id'), nullable=False)  # Add this line for the foreign key

#     property = db.relationship('Property', back_populates='maintenances', foreign_keys=[property_id])
#     staff = db.relationship('Staff', back_populates='maintenances', foreign_keys=[staff_id])  # Add this line for the relationship

#     def __repr__(self):
#         return f'<Maintenance {self.description}>'
from sqlalchemy_serializer import SerializerMixin
class Maintenance(db.Model,SerializerMixin):
    __tablename__ = 'maintenance'
    
    id = db.Column(db.Integer, primary_key=True)
    property_id = db.Column(db.Integer, db.ForeignKey('property.id', name='fk_maintenance_property_id'))
    request_date = db.Column(db.DateTime, nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(255), nullable=False)
    staff_id = db.Column(db.Integer, db.ForeignKey('staff.id', name='fk_maintenance_staff_id'), nullable=False)  # Add this line for the foreign key

    property = db.relationship('Property', back_populates='maintenances', foreign_keys=[property_id])
    staff = db.relationship('Staff', back_populates='maintenances', foreign_keys=[staff_id])  # Add this line for the relationship
    serialize_rules=("-property.maintenances","-staff.maintenances")
    def __repr__(self):
        return f'<Maintenance {self.description}>'
    
    def to_dict(self):
        return {
            "id":self.id,
            "description":self.description,
            "request_date":self.request_date,
            "property ":[{"description":self.property.description,"price":self.property.price} ],
            "staff":[{"name":self.staff.name,"role":self.staff.role} ]
        }
