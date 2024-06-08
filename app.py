from flask import Flask, request, jsonify, session, make_response
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from models.dbmodels import db, User
from flask_restful import Api, Resource
from flask_bcrypt import Bcrypt
import random
from twilio.rest import Client
import re

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///property.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'super_secret_key'  # Add a secret key for session management

db.init_app(app)
migrate = Migrate(app, db)
bcrypt = Bcrypt(app)
api = Api(app)

# Initialize Twilio client
account_sid = 'AC4f4cd5cddd3bec3dcd48966c524fb3ed'
auth_token = 'd98443c6a1dc57cf0222cc082f4382a1'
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

if __name__ == '__main__':
    app.run(port=5555, debug=True)


