

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .user import User
from .property import Property, PropertyImage
from .payment import Payments
from .leaseagreement import LeaseAgreement
from .staff import Staff
from .maintenance import Maintenance
