
from flask import Flask, request, jsonify, session, make_response
from flask_restful import Resource, Api
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from mpesa import lipa_na_mpesa_online
from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments, PropertyImage
from flask_bcrypt import Bcrypt
import random
from twilio.rest import Client
import re
import cloudinary
import cloudinary.uploader
import cloudinary.api

cloudinary.config(
    cloud_name='dvf8xlpcf',
    api_key='***REMOVED***',
    api_secret='***REMOVED***'
)


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///property.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = '***REMOVED***' 

db.init_app(app)
migrate = Migrate(app, db)
bcrypt = Bcrypt(app)
api = Api(app)

# Initialize Twilio client
account_sid = '***REMOVED***'
auth_token = '***REMOVED***'
twilio_phone_number = '+17065234536'
client = Client(account_sid, auth_token)

@app.route('/')
def home():
    return "Welcome to the property management system!"

class SignUp(Resource):
    def post(self):
        try:
            data = request.json
            if not all(key in data for key in ["username", "email", "password", "confirmPassword", "user_role", "contact"]):
                return make_response(jsonify({'Error': "Missing required fields"}), 400)
            if data["password"] != data["confirmPassword"]:
                return make_response(jsonify({"Message": "Passwords do not match"}), 401)

            username = data["username"]
            email = data["email"]
            user_role = data["user_role"]
            password = bcrypt.generate_password_hash(data["password"]).decode('utf-8')
            contact = data["contact"]
            if not self.validate_phone_number(contact):
                return make_response(jsonify({"Error": "Invalid phone number format"}), 400)
            otp = random.randint(100000, 999999)

            # Store the user data and OTP in the session for verification
            session['user_data'] = {
                'username': username,
                'email': email,
                'user_role': user_role,
                'password': password,
                'contact': contact,
                'otp': otp
            }

            self.send_otp_via_sms(contact, otp)

            return make_response(jsonify({"Message": "OTP sent. Please verify to complete registration"}), 200)

        except Exception as exc:
            return f"Error during registration: {exc}", 500

    def send_otp_via_sms(self, contact, otp):
        try:
            message = client.messages.create(
                body=f'Your OTP code is {otp}',
                from_=twilio_phone_number,  # Your Twilio phone number
                to=contact
            )
            print(message.sid)
        except Exception as e:
            print(f"Error sending SMS: {e}")

    def validate_phone_number(self, phone_number):
        pattern = re.compile(r'^\+\d{1,15}$')
        return (pattern.match(phone_number))

api.add_resource(SignUp, "/register")

class VerifyOTP(Resource):
    def post(self):
        try:
            data = request.json
            if 'otp' not in data:
                return jsonify({'Error': "Missing OTP"}), 400

            user_data = session.get('user_data')
            if not user_data:
                return make_response(jsonify({'Error': "No registration data found"}), 400)

            if data['otp'] == str(user_data['otp']):
                new_user = User(
                    username=user_data['username'],
                    email=user_data['email'],
                    user_role=user_data['user_role'],
                    password=user_data['password'],
                    contact=user_data['contact']
                )
                db.session.add(new_user)
                db.session.commit()
                session.pop('user_data')
                return jsonify({"Message": "User registered successfully"}), 201
            else:
                return jsonify({"Error": "Invalid OTP"}), 401

        except Exception as exc:
            return f"Error during OTP verification: {exc}", 500

api.add_resource(VerifyOTP, "/verify-otp")

class Login(Resource):
    def post(self):
        try:
            data = request.json
            if not all(key in data for key in ["email", "password"]):
                return make_response(jsonify({'Error': "Missing required fields"}), 400)
            
            email = data["email"]
            password = data["password"]

            user = User.query.filter_by(email=email).first()
            if user and bcrypt.check_password_hash(user.password, password):
                otp = random.randint(100000, 999999)
                session['login_data'] = {
                    'email': email,
                    'otp': otp
                }

                self.send_otp_via_sms(user.contact, otp)

                return make_response(jsonify({"Message": "OTP sent. Please verify to complete login"}), 200)
            else:
                return make_response(jsonify({"Error": "Invalid email or password"}), 401)

        except Exception as exc:
            return f"Error during login: {exc}", 500

    def send_otp_via_sms(self, contact, otp):
        try:
            message = client.messages.create(
                body=f'Your OTP code is {otp}',
                from_='+18288092107',  # Your Twilio phone number
                to=contact
            )
            print(message.sid)
        except Exception as e:
            print(f"Error sending SMS: {e}")

api.add_resource(Login, "/login")

class VerifyLoginOTP(Resource):
    def post(self):
        try:
            data = request.json
            if 'otp' not in data:
                return make_response(jsonify({'Error': "Missing OTP"}), 400)

            login_data = session.get('login_data')
            if not login_data:
                return make_response(jsonify({'Error': "No login data found"}), 400)

            if data['otp'] == str(login_data['otp']):
                session.pop('login_data')
                return make_response(jsonify({"Message": "Login successful"}), 200)
            else:
                return make_response(jsonify({"Error": "Invalid OTP"}), 401)

        except Exception as exc:
            return make_response(f"Error during OTP verification: {exc}", 500)

api.add_resource(VerifyLoginOTP, "/verify-login-otp")

class PropertyResource(Resource):
    def post(self):
        data = request.form
        files = request.files.getlist('images')

        # Create the property
        property = Property(
            name=data.get('name'),
            landlord_id=data.get('landlord_id'),
            description=data.get('description'),
            status=data.get('status'),
            bedrooms=data.get('bedrooms'),
            price=data.get('price'),
            size=data.get('size'),
            location=data.get('location'),
            contact=data.get('contact'),
            longitude=data.get('longitude'),
            latitude=data.get('latitude'),
            discount=data.get('discount')
        )
        db.session.add(property)
        db.session.commit()

        # Upload images to Cloudinary
        for index, file in enumerate(files):
            upload_result = cloudinary.uploader.upload(file)
            property_image = PropertyImage(
                property_id=property.id,
                url=upload_result['url'],
                is_main=index == 0  # The first image is the main image
            )
            db.session.add(property_image)
        db.session.commit()

        return {'message': 'Property created successfully'}, 201

api.add_resource(PropertyResource, '/properties')

class MpesaPaymentResource(Resource):
    def post(self):
        data = request.get_json()
        phone_number = data.get('phone_number')
        amount = data.get('amount')
        property_id = data.get('property_id')
        
        # Validate the input data
        if not phone_number or not amount or not property_id:
            return {'error': 'Invalid input data'}, 400
        
        # Make the M-Pesa payment request
        account_reference = f'Property_{property_id}'
        transaction_desc = f'Payment for Property ID {property_id}'
        response = lipa_na_mpesa_online(phone_number, amount, account_reference, transaction_desc)
        
        # Check if the request was successful
        if response.get('ResponseCode') == '0':
            transaction_id = response.get('CheckoutRequestID')
            
            # Save the payment to the database
            new_payment = Payments(
                property_id=property_id,
                amount=amount,
                transaction_id=transaction_id,
                status='Pending'
            )
            db.session.add(new_payment)
            db.session.commit()
            
            return {'message': 'Payment request successful', 'transaction_id': transaction_id}, 201
        else:
            return {'error': 'Payment request failed', 'details': response}, 500

api.add_resource(MpesaPaymentResource, '/api/payments/mpesa')


class LeaseAgreementResource(Resource):
    def get(self, lease_id=None):
        if lease_id:
            lease = LeaseAgreement.query.get(lease_id)
            if not lease:
                return {"message": "Lease agreement not found"}, 404
            return jsonify(lease.serialize())
        else:
            leases = LeaseAgreement.query.all()
            return jsonify([lease.serialize() for lease in leases])
    
    def post(self):
        data = request.get_json()
        lease = LeaseAgreement(
            username=data['username'],
            role=data['role'],
            startdate=data['startdate'],
            enddate=data['enddate'],
            tenant_id=data['tenant_id'],
            rentamount=data['rentamount'],
            property_id=data['property_id'],
            payment_id=data.get('payment_id')
        )
        db.session.add(lease)
        db.session.commit()
        return jsonify(lease.serialize()), 201

    def put(self, lease_id):
        lease = LeaseAgreement.query.get(lease_id)
        if not lease:
            return {"message": "Lease agreement not found"}, 404
        data = request.get_json()
        lease.username = data['username']
        lease.role = data['role']
        lease.startdate = data['startdate']
        lease.enddate = data['enddate']
        lease.tenant_id = data['tenant_id']
        lease.rentamount = data['rentamount']
        lease.property_id = data['property_id']
        lease.payment_id = data.get('payment_id')
        db.session.commit()
        return jsonify(lease.serialize())

    def delete(self, lease_id):
        lease = LeaseAgreement.query.get(lease_id)
        if not lease:
            return {"message": "Lease agreement not found"}, 404
        db.session.delete(lease)
        db.session.commit()
        return {"message": "Lease agreement deleted"}, 204

api.add_resource(LeaseAgreementResource, '/leases', '/leases/<int:lease_id>')


class PropertyResource(Resource):
    def get(self, property_id=None):
        if property_id:
            property = Property.query.get(property_id)
            if not property:
                return {'message': 'Property not found'}, 404
            return jsonify(property)
        else:
            properties = Property.query.all()
            return jsonify([property for property in properties])
    
    def post(self):
        data = request.get_json()
        new_property = Property(
            name=data.get('name'),
            landlord_id=data.get('landlord_id'),
            description=data.get('description'),
            status=data.get('status'),
            bedrooms=data.get('bedrooms'),
            price=data.get('price'),
            size=data.get('size'),
            location=data.get('location'),
            contact=data.get('contact'),
            longitude=data.get('longitude'),
            latitude=data.get('latitude'),
            discount=data.get('discount', 0.0)
        )
        db.session.add(new_property)
        db.session.commit()
        return jsonify(new_property)
    
    def put(self, property_id):
        data = request.get_json()
        property = Property.query.get(property_id)
        if not property:
            return {'message': 'Property not found'}, 404
        property.name = data.get('name', property.name)
        property.landlord_id = data.get('landlord_id', property.landlord_id)
        property.description = data.get('description', property.description)
        property.status = data.get('status', property.status)
        property.bedrooms = data.get('bedrooms', property.bedrooms)
        property.price = data.get('price', property.price)
        property.size = data.get('size', property.size)
        property.location = data.get('location', property.location)
        property.contact = data.get('contact', property.contact)
        property.longitude = data.get('longitude', property.longitude)
        property.latitude = data.get('latitude', property.latitude)
        property.discount = data.get('discount', property.discount)
        db.session.commit()
        return jsonify(property)
    
    def delete(self, property_id):
        property = Property.query.get(property_id)
        if not property:
            return {'message': 'Property not found'}, 404
        db.session.delete(property)
        db.session.commit()
        return {'message': 'Property deleted'}

api.add_resource(PropertyResource, '/properties', '/properties/<int:property_id>')

if __name__ == '__main__':
    app.run(port=5555, debug=True)
