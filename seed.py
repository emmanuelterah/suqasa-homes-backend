# # # # # # # # from datetime import datetime
# # # # # # # # from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments
# # # # # # # # from app import app

# # # # # # # # def seed_data():
# # # # # # # #     with app.app_context():
# # # # # # # #         db.create_all()

# # # # # # # #         # Create Users
# # # # # # # #         user1 = User(username="john_doe", email="john@example.com", user_role="tenant", password="password", contact=1234567890)
# # # # # # # #         user2 = User(username="jane_smith", email="jane@example.com", user_role="landlord", password="password", contact=9876543210)

# # # # # # # #         # Create Property
# # # # # # # #         property1 = Property(request_date=datetime.now().time(), landlord_id=2, description="Cozy apartment in the city center", status="available", bedrooms="2", price=1200, size=850, location="Downtown", contact=9876543210)

# # # # # # # #         # Create Lease Agreement
# # # # # # # #         lease_agreement1 = LeaseAgreement(username="john_doe", role="tenant", startdate=datetime(2023, 1, 1), enddate=datetime(2024, 1, 1), tenant_id=1, rentamount=1200, property_id=1)

# # # # # # # #         # Create Payments
# # # # # # # #         payment1 = Payments(title="January Rent", tenant_id=1, paymentamount=1200.0, payment_date=datetime(2023, 1, 5), payment_id=1, leaseagreement_id=1, paymentmethod=1, property_id=1)

# # # # # # # #         # Create Maintenance Request
# # # # # # # #         maintenance1 = Maintenance(property_id=1, request_date=datetime(2023, 2, 15), description="Leaky faucet in the kitchen", status="pending")

# # # # # # # #         # Create Staff
# # # # # # # #         staff1 = Staff(name="Mike Johnson", contact=5551234567, occupation="Plumber", maintenance_id=1)

# # # # # # # #         db.session.add(user1)
# # # # # # # #         db.session.add(user2)
# # # # # # # #         db.session.add(property1)
# # # # # # # #         db.session.add(lease_agreement1)
# # # # # # # #         db.session.add(payment1)
# # # # # # # #         db.session.add(maintenance1)
# # # # # # # #         db.session.add(staff1)

# # # # # # # #         db.session.commit()

# # # # # # # # if __name__ == '__main__':
# # # # # # # #     seed_data()


# # # # # # # from datetime import datetime
# # # # # # # from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments
# # # # # # # from app import app

# # # # # # # def seed_data():
# # # # # # #     with app.app_context():
# # # # # # #         db.create_all()

# # # # # # #         # Create Users
# # # # # # #         user1 = User(username="john_doe", email="john@example.com", user_role="tenant", password="password", contact=1234567890)
# # # # # # #         user2 = User(username="jane_smith", email="jane@example.com", user_role="landlord", password="password", contact=9876543210)

# # # # # # #         # Add Users to the session
# # # # # # #         db.session.add(user1)
# # # # # # #         db.session.add(user2)
# # # # # # #         db.session.commit()

# # # # # # #         # Create Property
# # # # # # #         property1 = Property(request_date=datetime.now().time(), landlord_id=user2.id, description="Cozy apartment in the city center", status="available", bedrooms="2", price=1200, size=850, location="Downtown", contact=9876543210)

# # # # # # #         # Add Property to the session
# # # # # # #         db.session.add(property1)
# # # # # # #         db.session.commit()

# # # # # # #         # Create Lease Agreement
# # # # # # #         lease_agreement1 = LeaseAgreement(username="john_doe", role="tenant", startdate=datetime(2023, 1, 1), enddate=datetime(2024, 1, 1), tenant_id=user1.id, rentamount=1200, property_id=property1.id)

# # # # # # #         # Add Lease Agreement to the session
# # # # # # #         db.session.add(lease_agreement1)
# # # # # # #         db.session.commit()

# # # # # # #         # Create Payments
# # # # # # #         payment1 = Payments(title="January Rent", tenant_id=user1.id, paymentamount=1200.0, payment_date=datetime(2023, 1, 5), payment_id=1, leaseagreement_id=lease_agreement1.id, paymentmethod=1, property_id=property1.id)

# # # # # # #         # Add Payments to the session
# # # # # # #         db.session.add(payment1)
# # # # # # #         db.session.commit()

# # # # # # #         # Create Maintenance Request
# # # # # # #         maintenance1 = Maintenance(property_id=property1.id, request_date=datetime(2023, 2, 15), description="Leaky faucet in the kitchen", status="pending")

# # # # # # #         # Add Maintenance to the session
# # # # # # #         db.session.add(maintenance1)
# # # # # # #         db.session.commit()

# # # # # # #         # Create Staff
# # # # # # #         staff1 = Staff(name="Mike Johnson", contact=5551234567, occupation="Plumber", maintenance_id=maintenance1.id)

# # # # # # #         # Add Staff to the session
# # # # # # #         db.session.add(staff1)
# # # # # # #         db.session.commit()

# # # # # # # if __name__ == '__main__':
# # # # # # #     seed_data()


# # # # # # from datetime import datetime
# # # # # # from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments
# # # # # # from app import app

# # # # # # def seed_data():
# # # # # #     with app.app_context():
# # # # # #         db.create_all()

# # # # # #         # Create Users
# # # # # #         user1 = User(username="john_doe", email="john@example.com", user_role="tenant", password="password", contact=1234567890)
# # # # # #         user2 = User(username="jane_smith", email="jane@example.com", user_role="landlord", password="password", contact=9876543210)

# # # # # #         # Add Users to the session
# # # # # #         db.session.add(user1)
# # # # # #         db.session.add(user2)
# # # # # #         db.session.commit()

# # # # # #         # Create Property
# # # # # #         property1 = Property(request_date=datetime.now().time(), landlord_id=user2.id, description="Cozy apartment in the city center", status="available", bedrooms="2", price=1200, size=850, location="Downtown", contact=9876543210)

# # # # # #         # Add Property to the session
# # # # # #         db.session.add(property1)
# # # # # #         db.session.commit()

# # # # # #         # Create Lease Agreement
# # # # # #         lease_agreement1 = LeaseAgreement(username="john_doe", role="tenant", startdate=datetime(2023, 1, 1), enddate=datetime(2024, 1, 1), tenant_id=user1.id, rentamount=1200, property_id=property1.id)

# # # # # #         # Add Lease Agreement to the session
# # # # # #         db.session.add(lease_agreement1)
# # # # # #         db.session.commit()

# # # # # #         # Create Payments
# # # # # #         payment1 = Payments(title="January Rent", tenant_id=user1.id, paymentamount=1200.0, payment_date=datetime(2023, 1, 5), payment_id=1, leaseagreement_id=lease_agreement1.id, paymentmethod=1, property_id=property1.id)

# # # # # #         # Add Payments to the session
# # # # # #         db.session.add(payment1)
# # # # # #         db.session.commit()

# # # # # #         # Create Maintenance Request
# # # # # #         maintenance1 = Maintenance(property_id=property1.id, request_date=datetime(2023, 2, 15), description="Leaky faucet in the kitchen", status="pending")

# # # # # #         # Add Maintenance to the session
# # # # # #         db.session.add(maintenance1)
# # # # # #         db.session.commit()

# # # # # #         # Create Staff
# # # # # #         staff1 = Staff(name="Mike Johnson", contact=5551234567, occupation="Plumber", maintenance_id=maintenance1.id)

# # # # # #         # Add Staff to the session
# # # # # #         db.session.add(staff1)
# # # # # #         db.session.commit()

# # # # # # if __name__ == '__main__':
# # # # # #     seed_data()


# # # # # from datetime import datetime
# # # # # from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments
# # # # # from app import app

# # # # # def seed_data():
# # # # #     with app.app_context():
# # # # #         db.create_all()

# # # # #         # Create Users
# # # # #         user1 = User(username="john_doe", email="john@example.com", user_role="tenant", password="password", contact=1234567890)
# # # # #         user2 = User(username="jane_smith", email="jane@example.com", user_role="landlord", password="password", contact=9876543210)

# # # # #         # Add Users to the session
# # # # #         db.session.add(user1)
# # # # #         db.session.add(user2)
# # # # #         db.session.commit()

# # # # #         # Create Property
# # # # #         property1 = Property(request_date=datetime.now().time(), landlord_id=user2.id, description="Cozy apartment in the city center", status="available", bedrooms="2", price=1200, size=850, location="Downtown", contact=9876543210)

# # # # #         # Add Property to the session
# # # # #         db.session.add(property1)
# # # # #         db.session.commit()

# # # # #         # Create Lease Agreement
# # # # #         lease_agreement1 = LeaseAgreement(username="john_doe", role="tenant", startdate=datetime(2023, 1, 1), enddate=datetime(2024, 1, 1), tenant_id=user1.id, rentamount=1200, property_id=property1.id)

# # # # #         # Add Lease Agreement to the session
# # # # #         db.session.add(lease_agreement1)
# # # # #         db.session.commit()

# # # # #         # Create Payments
# # # # #         payment1 = Payments(title="January Rent", tenant_id=user1.id, paymentamount=1200.0, payment_date=datetime(2023, 1, 5), payment_id=1, leaseagreement_id=lease_agreement1.id, paymentmethod=1, property_id=property1.id)

# # # # #         # Add Payments to the session
# # # # #         db.session.add(payment1)
# # # # #         db.session.commit()

# # # # #         # Create Maintenance Request
# # # # #         maintenance1 = Maintenance(property_id=property1.id, request_date=datetime(2023, 2, 15), description="Leaky faucet in the kitchen", status="pending")

# # # # #         # Add Maintenance to the session
# # # # #         db.session.add(maintenance1)
# # # # #         db.session.commit()

# # # # #         # Create Staff
# # # # #         staff1 = Staff(name="Mike Johnson", contact=5551234567, occupation="Plumber", maintenance_id=maintenance1.id)

# # # # #         # Add Staff to the session
# # # # #         db.session.add(staff1)
# # # # #         db.session.commit()

# # # # # if __name__ == '__main__':
# # # # #     seed_data()


# # # # from datetime import datetime
# # # # from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments
# # # # from app import app

# # # # def seed_data():
# # # #     with app.app_context():
# # # #         db.create_all()

# # # #         # Create Users
# # # #         user1 = User(username="john_doe", email="john@example.com", user_role="tenant", password="password", contact=1234567890)
# # # #         user2 = User(username="jane_smith", email="jane@example.com", user_role="landlord", password="password", contact=9876543210)

# # # #         # Add Users to the session
# # # #         db.session.add(user1)
# # # #         db.session.add(user2)
# # # #         db.session.commit()

# # # #         # Create Property
# # # #         property1 = Property(request_date=datetime.now().time(), landlord_id=user2.id, description="Cozy apartment in the city center", status="available", bedrooms="2", price=1200, size=850, location="Downtown", contact=9876543210)

# # # #         # Add Property to the session
# # # #         db.session.add(property1)
# # # #         db.session.commit()

# # # #         # Create Lease Agreement
# # # #         lease_agreement1 = LeaseAgreement(username="john_doe", role="tenant", startdate=datetime(2023, 1, 1), enddate=datetime(2024, 1, 1), tenant_id=user1.id, rentamount=1200, property_id=property1.id)

# # # #         # Add Lease Agreement to the session
# # # #         db.session.add(lease_agreement1)
# # # #         db.session.commit()

# # # #         # Create Payments
# # # #         payment1 = Payments(title="January Rent", tenant_id=user1.id, paymentamount=1200.0, payment_date=datetime(2023, 1, 5), leaseagreement_id=lease_agreement1.id, paymentmethod=1, property_id=property1.id)

# # # #         # Add Payments to the session
# # # #         db.session.add(payment1)
# # # #         db.session.commit()

# # # #         # Create Maintenance Request
# # # #         maintenance1 = Maintenance(property_id=property1.id, request_date=datetime(2023, 2, 15), description="Leaky faucet in the kitchen", status="pending")

# # # #         # Add Maintenance to the session
# # # #         db.session.add(maintenance1)
# # # #         db.session.commit()

# # # #         # Create Staff
# # # #         staff1 = Staff(name="Mike Johnson", contact=5551234567, occupation="Plumber", maintenance_id=maintenance1.id)

# # # #         # Add Staff to the session
# # # #         db.session.add(staff1)
# # # #         db.session.commit()

# # # # if __name__ == '__main__':
# # # #     seed_data()


# # # from datetime import datetime
# # # from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments
# # # from app import app

# # # def seed_data():
# # #     with app.app_context():
# # #         db.create_all()

# # #         # Create Users
# # #         user1 = User(username="john_doe", email="john@example.com", user_role="tenant", password="password", contact=1234567890)
# # #         user2 = User(username="jane_smith", email="jane@example.com", user_role="landlord", password="password", contact=9876543210)

# # #         # Add Users to the session
# # #         db.session.add(user1)
# # #         db.session.add(user2)
# # #         db.session.commit()

# # #         # Create Property
# # #         property1 = Property(request_date=datetime.now().time(), landlord_id=user2.id, description="Cozy apartment in the city center", status="available", bedrooms="2", price=1200, size=850, location="Downtown", contact=9876543210)

# # #         # Add Property to the session
# # #         db.session.add(property1)
# # #         db.session.commit()

# # #         # Create Lease Agreement
# # #         lease_agreement1 = LeaseAgreement(username="john_doe", role="tenant", startdate=datetime(2023, 1, 1), enddate=datetime(2024, 1, 1), tenant_id=user1.id, rentamount=1200, property_id=property1.id)

# # #         # Add Lease Agreement to the session
# # #         db.session.add(lease_agreement1)
# # #         db.session.commit()

# # #         # Create Payments
# # #         payment1 = Payments(title="January Rent", tenant_id=user1.id, paymentamount=1200.0, payment_date=datetime(2023, 1, 5), leaseagreement_id=lease_agreement1.id, paymentmethod=1, property_id=property1.id)

# # #         # Add Payments to the session
# # #         db.session.add(payment1)
# # #         db.session.commit()

# # #         # Create Maintenance Request
# # #         maintenance1 = Maintenance(property_id=property1.id, request_date=datetime(2023, 2, 15), description="Leaky faucet in the kitchen", status="pending")

# # #         # Add Maintenance to the session
# # #         db.session.add(maintenance1)
# # #         db.session.commit()

# # #         # Create Staff
# # #         staff1 = Staff(name="Mike Johnson", contact=5551234567, occupation="Plumber", maintenance_id=maintenance1.id)

# # #         # Add Staff to the session
# # #         db.session.add(staff1)
# # #         db.session.commit()

# # # if __name__ == '__main__':
# # #     seed_data()


# # from datetime import datetime
# # from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments
# # from app import app

# # def seed_data():
# #     with app.app_context():
# #         db.create_all()

# #         # Create Users
# #         user1 = User(username="john_doe", email="john@example.com", user_role="tenant", password="password", contact=1234567890)
# #         user2 = User(username="jane_smith", email="jane@example.com", user_role="landlord", password="password", contact=9876543210)

# #         # Add Users to the session
# #         db.session.add(user1)
# #         db.session.add(user2)
# #         db.session.commit()

# #         # Create Property
# #         property1 = Property(landlord_id=user2.id, description="Cozy apartment in the city center", status="available", bedrooms="2", price=1200, size=850, location="Downtown", contact=9876543210)

# #         # Add Property to the session
# #         db.session.add(property1)
# #         db.session.commit()

# #         # Create Lease Agreement
# #         lease_agreement1 = LeaseAgreement(username="john_doe", role="tenant", startdate=datetime(2023, 1, 1), enddate=datetime(2024, 1, 1), tenant_id=user1.id, rentamount=1200, property_id=property1.id)

# #         # Add Lease Agreement to the session
# #         db.session.add(lease_agreement1)
# #         db.session.commit()

# #         # Create Payments
# #         payment1 = Payments(title="January Rent", tenant_id=user1.id, paymentamount=1200.0, payment_date=datetime(2023, 1, 5), leaseagreement_id=lease_agreement1.id, paymentmethod=1, property_id=property1.id)

# #         # Add Payments to the session
# #         db.session.add(payment1)
# #         db.session.commit()

# #         # Create Maintenance Request
# #         maintenance1 = Maintenance(property_id=property1.id, request_date=datetime(2023, 2, 15), description="Leaky faucet in the kitchen", status="pending")

# #         # Add Maintenance to the session
# #         db.session.add(maintenance1)
# #         db.session.commit()

# #         # Create Staff
# #         staff1 = Staff(name="Mike Johnson", contact=5551234567, occupation="Plumber", maintenance_id=maintenance1.id)

# #         # Add Staff to the session
# #         db.session.add(staff1)
# #         db.session.commit()

# # if __name__ == '__main__':
# #     seed_data()


# from datetime import datetime
# from models.dbmodels import db, User, Property, Maintenance, LeaseAgreement, Payments
# from app import app

# def clear_data():
#     """
#     Delete all existing records from database tables.
#     """
#     db.session.query(User).delete()
#     db.session.query(Staff).delete()
#     db.session.query(Property).delete()
#     db.session.query(Maintenance).delete()
#     db.session.query(LeaseAgreement).delete()
#     db.session.query(Payments).delete()
#     db.session.commit()
# def seed_data():
#     with app.app_context():
#         db.create_all()

#         # Create Users
#         user1 = User(username="john_doe", email="john@example.com", user_role="tenant", password="password", contact=1234567890 ,image="https://media.istockphoto.com/id/1455038582/photo/rain-drop.webp?b=1&s=170667a&w=0&k=20&c=0czyea70W_dp0R70hJE4m1ljfmb4qgXhj_j6Rj9NsuY=" , description="Wazimu", location="Nairobi")
#         user2 = User(username="jane_smith", email="jane@example.com", user_role="landlord", password="password", contact=9876543210, image= "https://media.istockphoto.com/id/1937268969/photo/abstract-explosion-of-peony-flower.webp?b=1&s=170667a&w=0&k=20&c=gDuDzOq3JmkHICeGkiMvwli0YW_xbjDDPA4YFSqwstc=", description="Crazy", location="Kisumu") 

#         # Add Users to the session
#         db.session.add(user1)
#         db.session.add(user2)
#         db.session.commit()

#         # Create Property
#         property1 = Property(landlord_id=user2.id, description="Cozy apartment in the city center", status="available", bedrooms="2", price=1200, size=850, location="Downtown", contact=9876543210)

#         # Add Property to the session
#         db.session.add(property1)
#         db.session.commit()

#         # Create Lease Agreement
#         lease_agreement1 = LeaseAgreement(username="john_doe", role="tenant", startdate=datetime(2023, 1, 1), enddate=datetime(2024, 1, 1), tenant_id=user1.id, rentamount=1200, property_id=property1.id)

#         # Add Lease Agreement to the session
#         db.session.add(lease_agreement1)
#         db.session.commit()

#         # Create Payments
#         payment1 = Payments(title="January Rent", tenant_id=user1.id, paymentamount=1200.0, payment_date=datetime(2023, 1, 5), leaseagreement_id=lease_agreement1.id, paymentmethod=1, property_id=property1.id)

#         # Add Payments to the session
#         db.session.add(payment1)
#         db.session.commit()

#         # Create Maintenance Request
#         maintenance1 = Maintenance(property_id=property1.id, request_date=datetime(2023, 2, 15), description="Leaky faucet in the kitchen", status="pending")

#         # Add Maintenance to the session
#         db.session.add(maintenance1)
#         db.session.commit()
# clear_data()

# if __name__ == '__main__':
#     seed_data()

from datetime import datetime
from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments
from app import app

def clear_data():
    """
    Delete all existing records from database tables.
    """
    with app.app_context():
        User.query.delete()
        Staff.query.delete()
        Property.query.delete()
        Maintenance.query.delete()
        LeaseAgreement.query.delete()
        Payments.query.delete()
        db.session.commit()
def seed_data():
    with app.app_context():
        # Create Users
        user1 = User(username="john_doe", email="john@example.com", user_role="tenant", password="password", contact=1234567890 ,image="https://media.istockphoto.com/id/1455038582/photo/rain-drop.webp?b=1&s=170667a&w=0&k=20&c=0czyea70W_dp0R70hJE4m1ljfmb4qgXhj_j6Rj9NsuY=" , description="Wazimu", location="Nairobi")
        user2 = User(username="jane_smith", email="jane@example.com", user_role="landlord", password="password", contact=9876543210, image= "https://media.istockphoto.com/id/1937268969/photo/abstract-explosion-of-peony-flower.webp?b=1&s=170667a&w=0&k=20&c=gDuDzOq3JmkHICeGkiMvwli0YW_xbjDDPA4YFSqwstc=", description="Crazy", location="Kisumu") 
        user3 = User(username="Admin", email="eliabkaran7884@gmail.com", user_role="admin", password="password", contact=1234567890 ,image="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcS0qpSzEWq3ENMlKWMc6y7DneheFsjbGOk88A&s", description="Camao Camao Camavinga", location="Kahawa Sukari")
        # Add Users to the session
        db.session.add(user1)
        db.session.add(user2)
        db.session.add(user3)
        db.session.commit()

        staff1=Staff(name="Eliab",role="Landlord",contact=254719268299)
        staff2=Staff(name="Karan",role="Tenant",contact=254712345623)
        # Add Users to the session
        db.session.add(staff1)
        db.session.add(staff2)
        db.session.commit()

        # Create Property
        property1 = Property(landlord_id=user2.id, description="Cozy apartment in the city center", status="available", bedrooms="2", price=1200, image="https://media.istockphoto.com/id/1455038582/photo/rain-drop.webp?b=1&s=170667a&w=0&k=20&c=0czyea70W_dp0R70hJE4m1ljfmb4qgXhj_j6Rj9NsuY=", size=850, location="Downtown", contact=9876543210)

        # Add Property to the session
        db.session.add(property1)
        db.session.commit()

        # Create Lease Agreement
        lease_agreement1 = LeaseAgreement(username="john_doe", role="tenant", startdate=datetime(2023, 1, 1), enddate=datetime(2024, 1, 1), tenant_id=user1.id, rentamount=1200, property_id=property1.id)

        # Add Lease Agreement to the session
        db.session.add(lease_agreement1)
        db.session.commit()

        # Create Payments
        payment1 = Payments(title="January Rent", tenant_id=user1.id, paymentamount=1200.0, payment_date=datetime(2023, 1, 5), leaseagreement_id=lease_agreement1.id, paymentmethod=1, property_id=property1.id)

        # Add Payments to the session
        db.session.add(payment1)
        db.session.commit()

        # Create Maintenance Request
        maintenance1 = Maintenance(property_id=property1.id, request_date=datetime(2023, 2, 15), description="Leaky faucet in the kitchen", status="pending", staff_id=staff1.id)

        # Add Maintenance to the session
        db.session.add(maintenance1)
        db.session.commit()
        print("seeded succesfully")

with app.app_context():
    clear_data()
    seed_data()
