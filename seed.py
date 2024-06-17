
from datetime import datetime
from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments, PropertyImage
from app import app

# def clear_data():
#     """
#     Delete all existing records from database tables.
#     """
#     with app.app_context():
#         db.session.query(User).delete()
#         db.session.query(Staff).delete()
#         db.session.query(Property).delete()
#         db.session.query(Maintenance).delete()
#         db.session.query(LeaseAgreement).delete()
#         db.session.query(Payments).delete()
#         db.session.commit()
# def seed_data():
#     with app.app_context():
#         # Create Users
#         user1 = User(username="john_doe", email="john@example.com", user_role="tenant", password="password", contact=1234567890 ,image="https://media.istockphoto.com/id/1455038582/photo/rain-drop.webp?b=1&s=170667a&w=0&k=20&c=0czyea70W_dp0R70hJE4m1ljfmb4qgXhj_j6Rj9NsuY=" , description="Wazimu", location="Nairobi")
#         user2 = User(username="jane_smith", email="jane@example.com", user_role="landlord", password="password", contact=9876543210, image= "https://media.istockphoto.com/id/1937268969/photo/abstract-explosion-of-peony-flower.webp?b=1&s=170667a&w=0&k=20&c=gDuDzOq3JmkHICeGkiMvwli0YW_xbjDDPA4YFSqwstc=", description="Crazy", location="Kisumu") 

#         # Add Users to the session
#         db.session.add(user1)
#         db.session.add(user2)
#         db.session.commit()

#         staff1=Staff(name="Eliab",role="Landlord",contact=254719268299, maintenance_id=1)
#         staff2=Staff(name="Karan",role="Tenant",contact=254712345623, maintenance_id=1)
#         # Add Users to the session
#         db.session.add(staff1)
#         db.session.add(staff2)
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
#         payment1 = Payments(title="January Rent", tenant_id=user1.id, amount=1200.0, timestamp=datetime(2023, 1, 5), leaseagreement_id=lease_agreement1.id, paymentmethod=1, property_id=property1.id)

#         # Add Payments to the session
#         db.session.add(payment1)
#         db.session.commit()

#         # Create Maintenance Request
#         maintenance1 = Maintenance(property_id=property1.id, request_date=datetime(2023, 2, 15), description="Leaky faucet in the kitchen", status="pending", staff_id=staff1.id)

#         # Add Maintenance to the session
#         db.session.add(maintenance1)
#         db.session.commit()

# if __name__ == '__main__':
#     clear_data()
#     seed_data()

# from .dbmodels import db, User, Property, PropertyImage, LeaseAgreement, Maintenance, Payments

def seed_data():
    with app.app_context():
        # Delete all existing records
        db.session.query(PropertyImage).delete()
        db.session.query(Property).delete()
        db.session.query(User).delete()
        db.session.query(LeaseAgreement).delete()
        db.session.query(Maintenance).delete()
        db.session.query(Payments).delete()

        # Add Users
        user1 = User(
            username="JohnDoe",
            email="john@example.com",
            user_role="tenant",
            password="password",
            contact=1234567890,
            image="profile.jpg",
            description="A tenant",
            location="City Center"
        )
        user2 = User(
            username="JaneSmith",
            email="jane@example.com",
            user_role="landlord",
            password="password",
            contact=9876543210,
            image="profile.jpg",
            description="A landlord",
            location="Downtown"
        )

        db.session.add(user1)
        db.session.add(user2)
        db.session.commit()

        # Add Properties
        property1 = Property(
            name="Cozy Apartment",
            landlord_id=user2.id,
            description="Cozy apartment in the city center",
            status="available",
            bedrooms="2",
            price=1200,
            size=850,
            location="Downtown",
            contact=9876543210,
            longitude=36.8219,
            latitude=-1.2921,
            discount=0.1
        )

        property2 = Property(
            name="Spacious Villa",
            landlord_id=user2.id,
            description="A spacious villa with a beautiful garden",
            status="available",
            bedrooms="4",
            price=3000,
            size=2000,
            location="Uptown",
            contact=1234567890,
            longitude=36.8220,
            latitude=-1.2922,
            discount=0.15
        )

        db.session.add(property1)
        db.session.add(property2)
        db.session.commit()

        # Add Property Images
        image1 = PropertyImage(
            property_id=property1.id,
            image_url="https://example.com/apartment.jpg",
            is_main=True
        )

        image2 = PropertyImage(
            property_id=property2.id,
            image_url="https://example.com/villa.jpg",
            is_main=True
        )

        db.session.add(image1)
        db.session.add(image2)
        db.session.commit()
        
                # Add Payments
        payment1 = Payments(
            title= 'januarys',
            tenant_id=user1.id,
            amount=1200,
            transaction_id=1,
            status='paid',
            timestamp=datetime(2024, 1, 1),
            property_id=property1.id,
            paymentmethod='mpesa',
            leaseagreement_id=1
        )

        payment2 = Payments(
            title= 'januarys',
            tenant_id=user1.id,
            amount=3000,
            transaction_id=1,
            status='paid',
            timestamp=datetime(2024, 1, 1),
            property_id=property2.id,
            paymentmethod='mpesa',
            leaseagreement_id=1
           
        )

        db.session.add(payment1)
        db.session.add(payment2)
        db.session.commit()

        # Add Lease Agreements
        lease1 = LeaseAgreement(
            username="leasie",
            role='landlord',
            property_id=property1.id,
            tenant_id=user1.id,
            startdate=datetime(2024, 1, 1),
            enddate=datetime(2025, 1, 1),
            rentamount=2000,
            payment_id=payment1.id
        )

        lease2 = LeaseAgreement(
            username="leasie",
            role='landlord',
            property_id=property2.id,
            tenant_id=user1.id,
            startdate=datetime(2024, 1, 1),
            enddate=datetime(2025, 1, 1),
            rentamount=2000,
            payment_id=payment1.id
        )

        db.session.add(lease1)
        db.session.add(lease2)
        db.session.commit()

        # Add Maintenances
        maintenance1 = Maintenance(
            property_id=property1.id,
            request_date=datetime(2025, 1, 1),
            description="Fix the leaking sink",
            status="in_progress",
            staff_id=1
        )

        maintenance2 = Maintenance(
            property_id=property2.id,
            request_date=datetime(2025, 1, 1),
            description="Repair the broken fence",
            status="completed",
            staff_id=1
        )

        db.session.add(maintenance1)
        db.session.add(maintenance2)
        db.session.commit()



if __name__ == "__main__":
    seed_data()