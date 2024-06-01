from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

from .user import User
from .property import Property
from .payment    import Payments
from .leaseagreements import LeaseAgreement
from .staff import Staff
from .maintenance import Maintenance