from datetime import datetime, time
from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments
from app import app

def seed_data():
    with app.app_context():
        # Drop and create all tables
        db.drop_all()
        db.create_all()

        # Create Users
        user1 = User(username='Enock_kibet', email='john@example.com', user_role='tenant', password='***REMOVED***', contact=1234567890)
        user2 = User(username='emmanuel_nyaanga', email='jane@example.com', user_role='tenant', password='***REMOVED***', contact=1234567891)
        user3 = User(username='admin', email='admin@example.com', user_role='admin', password='***REMOVED***', contact=1234567892)

        # Create Staff
        staff1 = Staff(name='Derrick joshua', contact=9876543210, occupation='Electrician', maintenance_id=1)
        staff2 = Staff(name='kyrie irving', contact=9876543211, occupation='Plumber', maintenance_id=2)

        # Create Properties
        property1 = Property(request_date=time(14, 0), user_id=1, description='2BHK Apartment', status='available', bedrooms='2', price=1200, size=800, location='Downtown', contact=1234567890)
        property2 = Property(request_date=time(14, 30), user_id=2, description='3BHK House', status='available', bedrooms='3', price=1800, size=1200, location='Uptown', contact=1234567891)

        # Add Users and Properties to the session
        db.session.add_all([user1, user2, user3, property1, property2])

        # Commit Users and Properties to get their IDs
        db.session.commit()

        # Create Lease Agreements
        leaseagreement1 = LeaseAgreement(username='john_doe', role='tenant', startdate=datetime(2023, 1, 1), enddate=datetime(2023, 12, 31), rentamount=1200, property_id=property1.id)
        leaseagreement2 = LeaseAgreement(username='jane_smith', role='tenant', startdate=datetime(2023, 2, 1), enddate=datetime(2024, 1, 31), rentamount=1800, property_id=property2.id)

        # Create Payments
        payment1 = Payments(title='Rent for January', tenant_id=user1.id, paymentamount=1200, payment_date=datetime(2023, 1, 1), payment_id=1, leaseagreement_id=leaseagreement1.id, paymentmethod=1, property_id=property1.id)
        payment2 = Payments(title='Rent for February', tenant_id=user2.id, paymentamount=1800, payment_date=datetime(2023, 2, 1), payment_id=2, leaseagreement_id=leaseagreement2.id, paymentmethod=1, property_id=property2.id)

        # Create Maintenance Requests
        maintenance1 = Maintenance(property_id=property1.id, request_date=datetime(2023, 3, 15), description='Leaky faucet in the kitchen', status='pending', user_id=user1.id, staff_id=staff2.id)
        maintenance2 = Maintenance(property_id=property2.id, request_date=datetime(2023, 4, 20), description='Electrical issue in the living room', status='completed', user_id=user2.id, staff_id=staff1.id)

        # Add all instances to the session
        db.session.add_all([leaseagreement1, leaseagreement2, payment1, payment2, maintenance1, maintenance2, staff1, staff2])

        # Commit the session
        db.session.commit()
        

        print("Database seeded!")
        db.session.close()

# if __name__ == '__main__':
#     seed_data()