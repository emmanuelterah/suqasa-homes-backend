from flask import Flask, request, jsonify, session, make_response
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from models.dbmodels import db, User
from flask_restful import Api, Resource
from flask_bcrypt import Bcrypt
import random
import vonage
import re
from flask_cors import CORS
# from python-dotenv import load_dotenv
# from jwt import encode,token
from models.dbmodels import Property,Staff,Payments,LeaseAgreement,Maintenance
from flask_jwt_extended import create_access_token
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///property.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = '***REMOVED***'  # Add a secret key for session management

db.init_app(app)
migrate = Migrate(app, db)
bcrypt = Bcrypt(app)
api = Api(app)
# Instantiate CORS
CORS(app,supports_credentials=True)

# Initialize Vonage client
api_key = '***REMOVED***'
api_secret = '***REMOVED***'
client = vonage.Client(key=api_key, secret=api_secret)
sms = vonage.Sms(client)

@app.route('/')
def home():
    return "Welcome to the property management system!"


import smtplib
import random
import re
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import request, make_response, jsonify, session
from flask_restful import Resource
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash
class SignUp(Resource):
    def post(self):
        try:
            data = request.json
            required_fields = ["username", "email", "password", "confirmPassword", "user_role", "contact"]
            
            # Check for required fields
            if not all(key in data for key in required_fields):
                return make_response(jsonify({'Error': "Missing required fields"}), 400)
            
            # Check if passwords match
            if data["password"] != data["confirmPassword"]:
                return make_response(jsonify({"Message": "Passwords do not match"}), 401)

            # Extract required fields
            username = data["username"]
            email = data["email"]
            user_role = data["user_role"]
            password = generate_password_hash(data["password"])
            contact = data["contact"]
            
            # Validate phone number
            if not self.validate_phone_number(contact):
                return make_response(jsonify({"Error": "Invalid phone number format"}), 400)
            
            # Generate OTP
            otp = str(random.randint(100000, 999999))

            # Extract optional fields
            image = data.get("image", None)
            description = data.get("description", None)
            location = data.get("location", None)

            # Store user data and OTP in session
            session['user_data'] = {
                'username': username,
                'email': email,
                'user_role': user_role,
                'password': password,
                'contact': contact,
                'otp': otp,
                'image': image,
                'description': description,
                'location': location
            }

            # Print OTP in the terminal for debugging
            print(f"Generated OTP: {otp}")

            # Send OTP via email
            self.send_otp_via_email(email, otp)

            return make_response(jsonify({"Message": "OTP sent. Please verify to complete registration"}), 200)

        except Exception as exc:
            return make_response(f"Error during registration: {exc}", 500)

    def send_otp_via_email(self, email, otp):
        try:
            # Define email sender and receiver
            sender_email = "eliabkaran7884@gmail.com"
            receiver_email = email
            password = "***REMOVED***"

            # Create the email subject and body
            subject = "Your Signup OTP Code"
            body = f"Your OTP code is {otp}"

            # Create a MIMEText object
            msg = MIMEMultipart()
            msg["From"] = sender_email
            msg["To"] = receiver_email
            msg["Subject"] = subject
            msg.attach(MIMEText(body, "plain"))

            # Connect to the server and send the email
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
            server.quit()

            print(f"Email sent successfully to {email} with OTP: {otp}")

        except Exception as e:
            print(f"Error sending email: {e}")

    def validate_phone_number(self, contact):
        pattern = re.compile(r'^\+\d{1,15}$')
        return pattern.match(contact)

class VerifyOTP(Resource):
    def post(self):
        try:
            data = request.json
            if 'otp' not in data:
                return make_response(jsonify({'Error': "Missing OTP"}), 400)

            user_data = session.get('user_data')
            if not user_data:
                return make_response(jsonify({'Error': "No registration data found"}), 400)

            if data['otp'] == user_data['otp']:  # Compare as strings
                new_user = User(
                    username=user_data['username'],
                    email=user_data['email'],
                    user_role=user_data['user_role'],
                    password=user_data['password'],
                    contact=user_data['contact'],
                    image=user_data.get('image'),  # Use the provided value
                    description=user_data.get('description'),
                    location=user_data.get('location'),
                    status='active'
                )
                db.session.add(new_user)
                db.session.commit()
                session.pop('user_data')
                return make_response(jsonify({"Message": "User registered successfully"}), 201)
            else:
                return make_response(jsonify({"Error": "Invalid OTP"}), 401)

        except Exception as exc:
            return make_response(f"Error during OTP verification: {exc}", 500)

api.add_resource(SignUp, "/register")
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
            if user and check_password_hash(user.password, password):
                otp = random.randint(100000, 999999)
                session['login_data'] = {
                    'user_id': user.id,
                    'email': email,
                    'otp': otp
                }

                self.send_otp_via_email(user.email, otp)
                access_token=create_access_token(identity={"username":user.username,"email":user.email})
                return make_response(jsonify({"Message": "OTP sent. Please verify to complete login","access_token":access_token}), 200)
            else:
                return make_response(jsonify({"Error": "Invalid email or password"}), 401)

        except Exception as exc:
            return make_response(f"Error during login: {exc}", 500)

    def send_otp_via_email(self, email, otp):
        try:
            sender_email = "eliabkaran7884@gmail.com"
            receiver_email = email
            password = "***REMOVED***"

            subject = "Your login OTP Code"
            body = f"Your OTP code is {otp}"

            msg = MIMEMultipart()
            msg["From"] = sender_email
            msg["To"] = receiver_email
            msg["Subject"] = subject
            msg.attach(MIMEText(body, "plain"))

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
            server.quit()

            print(f"Email sent successfully to {email} with OTP: {otp}")

        except Exception as e:
            print(f"Error sending email: {e}")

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
                session['user_id'] = login_data['user_id']  # Set user ID in session
                session.pop('login_data')
                return make_response(jsonify({"Message": "Login successful"}), 200)
            else:
                return make_response(jsonify({"Error": "Invalid OTP"}), 401)

        except Exception as exc:
            return make_response(f"Error during OTP verification: {exc}", 500)

api.add_resource(VerifyLoginOTP, "/verify-login-otp")

class CheckSession(Resource):
    def get(self):
        user_id = session.get('user_id')
        print(user_id)  # Debugging print statement

        if user_id:
            user = User.query.filter_by(id=user_id).first()
            
            if user:
                user_data = {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email
                }
                return make_response(jsonify(user_data), 200)

        return make_response(jsonify({'message': 'No active session found'}), 204)

api.add_resource(CheckSession, "/check-session")

class ForgotPassword(Resource):
    def post(self):
        try:
            data = request.json
            if 'email' not in data:
                return make_response(jsonify({'Error': "Missing required field: email"}), 400)
            
            email = data['email']
            user = User.query.filter_by(email=email).first()
            
            if not user:
                return make_response(jsonify({'Error': "Email not found"}), 404)
            
            reset_token = str(random.randint(100000, 999999))
            session['reset_password_data'] = {
                'user_id': user.id,
                'reset_token': reset_token
            }

            self.send_reset_token_via_email(email, reset_token)
            return make_response(jsonify({"Message": "Password reset token sent to email"}), 200)

        except Exception as exc:
            return make_response(f"Error during password reset request: {exc}", 500)

    def send_reset_token_via_email(self, email, reset_token):
        try:
            sender_email = "eliabkaran7884@gmail.com"
            receiver_email = email
            password = "***REMOVED***"

            subject = "Your Password Reset Token"
            body = f"Your password reset token is {reset_token}"

            msg = MIMEMultipart()
            msg["From"] = sender_email
            msg["To"] = receiver_email
            msg["Subject"] = subject
            msg.attach(MIMEText(body, "plain"))

            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(sender_email, password)
            server.sendmail(sender_email, receiver_email, msg.as_string())
            server.quit()

            print(f"Email sent successfully to {email} with reset token: {reset_token}")

        except Exception as e:
            print(f"Error sending email: {e}")

class ResetPassword(Resource):
    def post(self):
        try:
            data = request.json
            required_fields = ["reset_token", "new_password", "confirm_password"]

            if not all(key in data for key in required_fields):
                return make_response(jsonify({'Error': "Missing required fields"}), 400)

            reset_token = data["reset_token"]
            new_password = data["new_password"]
            confirm_password = data["confirm_password"]

            if new_password != confirm_password:
                return make_response(jsonify({"Error": "Passwords do not match"}), 400)

            reset_password_data = session.get('reset_password_data')
            if not reset_password_data or reset_token != reset_password_data['reset_token']:
                return make_response(jsonify({"Error": "Invalid or expired reset token"}), 400)

            user = User.query.get(reset_password_data['user_id'])
            if not user:
                return make_response(jsonify({"Error": "User not found"}), 404)

            user.password = generate_password_hash(new_password)
            db.session.commit()

            session.pop('reset_password_data')
            return make_response(jsonify({"Message": "Password reset successfully"}), 200)

        except Exception as exc:
            return make_response(f"Error during password reset: {exc}", 500)

api.add_resource(ForgotPassword, "/forgot-password")
api.add_resource(ResetPassword, "/reset-password")

# Route for getting all users and creating a new user
@app.route("/users", methods=["GET", "POST"])
def get_all_users():
    try:
        if request.method == "GET":
            all_users = [user.to_dict() for user in User.query.all()]
            return make_response(jsonify(all_users), 200)
        
        elif request.method == "POST":
            data = request.json
            required_fields = ["username", "email", "password", "confirmPassword", "user_role", "contact", "image", "description", "location"]
            if not all(key in data for key in required_fields):
                return make_response(jsonify({'Error': "Missing required fields"}), 400)
            if data["password"] != data["confirmPassword"]:
                return make_response(jsonify({"Message": "Passwords do not match"}), 401)
            
            username = data["username"]
            email = data["email"]
            user_role = data["user_role"]
            password = generate_password_hash(data["password"]).decode('utf-8')
            contact = data["contact"]
            image = data["image"]
            description = data["description"]
            location = data["location"]
            otp = random.randint(100000, 999999)
            
            new_user = User(
                username=username,
                email=email,
                user_role=user_role,
                password=password,
                contact=contact,
                image=image,
                description=description,
                location=location
            )
            db.session.add(new_user)
            db.session.commit()
            
            # Store the user data and OTP in the session for verification
            session['user_data'] = {
                'username': username,
                'email': email,
                'user_role': user_role,
                'password': password,
                'contact': contact,
                'otp': otp
            }

            return make_response(jsonify({'Message': f"User {new_user.username} created successfully"}), 201)
    
    except Exception as exc:
        return make_response(jsonify({"Error": str(exc)}), 500)

# Route for performing operations on a user
@app.route("/users/<int:id>", methods=["GET", "PATCH", "DELETE"])
def user_by_id(id):
    try:
        found_user = User.query.filter_by(id=id).first()
        if found_user:
            if request.method == "GET":
                return make_response(jsonify(found_user.to_dict()), 200)
            
            elif request.method == "PATCH":
                data = request.json
                # Validate required fields if needed or set defaults
                for attr, value in data.items():
                    if value is not None:
                        setattr(found_user, attr, value)
                db.session.commit()
                return make_response(jsonify({"Message": "User updated successfully"}), 200)
            
            elif request.method == "DELETE":
                db.session.delete(found_user)
                db.session.commit()
                return make_response(jsonify({"Message": "User deleted successfully"}), 200)
        else:
            return make_response(jsonify({"Error": "User not found"}), 404)
    
    except Exception as exc:
        return make_response(jsonify({"Error": str(exc)}), 500)


from datetime import datetime

def format_datetime(date_str, format="%Y-%m-%d"):
    try:
        # Assuming the incoming date string is in ISO format
        date_obj = datetime.fromisoformat(date_str)
        return date_obj.strftime(format)
    except ValueError:
        raise ValueError("Invalid date format")


@app.route("/maintainances", methods=["GET", "POST"])
def get_all_maintenances():
    try:
        if request.method == "GET":
            all_maintenances = [maintenance.to_dict() for maintenance in Maintenance.query.all()]
            print("GET all_maintenances:", all_maintenances)
            return make_response(jsonify(all_maintenances), 200)

        elif request.method == "POST":
            data = request.json
            required_fields = ["property_id", "request_date", "description", "status", "staff_id"]

            if not all(field in data for field in required_fields):
                return make_response(jsonify({'Error': "Missing required fields"}), 400)

            staff = Staff.query.filter_by(id=data["staff_id"]).first()
            if not staff:
                return make_response(jsonify({"Message": "Staff not found"}), 404)

            property_obj = Property.query.filter_by(id=data["property_id"]).first()
            if not property_obj:
                return make_response(jsonify({"Message": "Property not found"}), 404)

            try:
                request_date = datetime.strptime(data["request_date"], "%Y-%m-%d")
            except ValueError:
                return make_response(jsonify({'Error': "Invalid date format. Use YYYY-MM-DD."}), 400)

            new_maintenance = Maintenance(
                property_id=data["property_id"],
                request_date=request_date,
                description=data["description"],
                status=data["status"],
                staff_id=data["staff_id"]
            )

            db.session.add(new_maintenance)
            db.session.commit()

            print(f"New maintenance created: {new_maintenance.description}")
            return make_response(jsonify({'Message': f"{new_maintenance.description} created successfully"}), 201)

    except Exception as exc:
        print("Exception occurred:", str(exc))
        return jsonify({"Error": str(exc)}), 500
# Route fr  getting maintainances by id
@app.route("/maintainances/<int:id>",methods=["GET","PATCH","DELETE"])
def maintainance_by_id(id):
    try:
        found_maintaianance=Maintenance.query.filter_by(id=id).first()
        if found_maintaianance:
            if request.method=="GET":
                return make_response(found_maintaianance.to_dict(),200)
            
            elif request.method=="PATCH":
                data=request.json
                requiredFields=["property_id", "request_date", "description", "status", "staff_id"]
                if not isinstance(data,dict):
                       return make_response({"Error":"data type not allowed"},415)
                try:
                  request_date = datetime.strptime(data["request_date"], "%Y-%m-%d")
                except ValueError:
                  return make_response(jsonify({'Error': "Invalid date format. Use YYYY-MM-DD."}), 400)
                for attr,value in data.items():
                    data["request_date"]=request_date
                    if attr in requiredFields:
                        setattr(found_maintaianance,attr,value)
                    else:
                        print(f'Attribute {attr} not changeable')
                db.session.commit()
                return make_response(jsonify({"Message":"Maintainace updated successfully"}),200)
                # for attr in request.json:
                #     setattr(found_maintaianance,attr,request.json[attr])
                #     db.session.add(found_maintaianance)
                #     db.session.commit()
                #     return make_response({"Message":f"Maintainance updated successfully"},200)
            
            elif request.method=="DELETE":
                db.session.delete(found_maintaianance)
                db.session.commit()
                return make_response({"Message":f"Maintainance deleted successfully" },200)
        else:
            return make_response({"Error":"Maintainace not found"},404)
    except Exception as exc:
        return make_response({"Error":str(exc)})    
# Route for performng operations on staff
@app.route("/staffs",methods=["GET","POST"])
def get_all_staffs():
    try:
        if request.method=="GET":
            all_staffs=[staff.to_dict() for staff in Staff.query.all()]
            return make_response(jsonify(all_staffs),200)
        elif request.method=="POST":
            data=request.json
            required=["name","role","contact"]
            if not all(key in data for key in required):
                return make_response(jsonify({'Error': "Missing required fields"}), 400)
            new_staff=Staff(
                name=data["name"],
                role=data["role"],
                contact=data["contact"]
            )
            db.session.add(new_staff)
            db.session.commit()
            return make_response({"Message":f"Staff {new_staff.name} created successfully"},201)
    except Exception as exc:
        return make_response({"Message":str(exc)},500)
# Route for handling staff by id
@app.route("/staffs/<int:id>",methods=["GET","PATCH","DELETE"])
def staff_by_id(id):
    try:
        found_staff=Staff.query.filter_by(id=id).first()
        if found_staff:
            if request.method=="GET":
                return make_response(found_staff.to_dict(),200)
            
            elif request.method=="PATCH":
                data=request.json
                if not isinstance(data,dict):
                    return make_response(jsonify({"Errorr":"Dtaa type not allowed"}),415)
                required=["name","role","contact"]
                for attr,value in data.items():
                    if attr in required:
                        setattr(found_staff,attr,value)
                    else:print(f"Atrr {attr} is not changeable")
                db.session.commit()
                return make_response(jsonify({"Message":f"Staff {found_staff.username} updated successfully"}),200)
                # for attr in request.json:
                #     setattr(found_staff,attr,request.json[attr])
                #     db.session.add(found_staff)
                #     db.session.commit()
                #     return make_response({"Message":f"{found_staff.name} updated successfully"},200)
            
            elif request.method=="DELETE":
                db.session.delete(found_staff)
                db.session.commit()
                return make_response({"Message":f"{found_staff.name} deleted successfully" },200)
        else:
            return make_response({"Error":"User not found"},404)
    except Exception as exc:
        return make_response({"Error":str(exc)})

@app.route("/payments", methods=["GET", "POST"])
def get_all_payments():
    try:
        if request.method == "GET":
            all_payments = [payment.to_dict() for payment in Payments.query.all()]
            return make_response(jsonify(all_payments), 200)

        elif request.method == "POST":
            data = request.json
            required = ["title", "tenant_id", "paymentamount", "leaseagreement_id", "paymentmethod", "property_id", "payment_date"]

            # Check for missing fields
            if not all(key in data for key in required):
                return make_response(jsonify({'Error': "Missing required fields"}), 400)

            # Validate tenant
            tenant = User.query.filter_by(id=data["tenant_id"]).first()
            if not tenant:
                return make_response(jsonify({"Message": "Tenant not found"}), 401)

            # Validate property
            my_property = Property.query.filter_by(id=data["property_id"]).first()
            if not my_property:
                return make_response(jsonify({"Message": "Property not found"}), 401)

            # Validate lease agreement
            lease_agreement = LeaseAgreement.query.filter_by(id=data["leaseagreement_id"]).first()
            if not lease_agreement:
                return make_response(jsonify({"Message": "Lease agreement not found"}), 401)

            # Validate and parse payment_date
            try:
                payment_date = datetime.strptime(data["payment_date"], '%Y-%m-%d')
            except ValueError:
                return make_response(jsonify({"Message": "Invalid date format, should be YYYY-MM-DD"}), 400)

            # Create new payment
            new_payment = Payments(
                title=data["title"],
                tenant_id=data["tenant_id"],
                paymentamount=data["paymentamount"],
                leaseagreement_id=data["leaseagreement_id"],
                paymentmethod=data["paymentmethod"],
                property_id=data["property_id"],
                payment_date=payment_date
            )
            db.session.add(new_payment)
            db.session.commit()
            return make_response(jsonify({"Message": f"Payment '{new_payment.title}' created successfully"}), 201)

    except Exception as exc:
        db.session.rollback()
        return make_response(jsonify({"Message": str(exc)}), 500)


@app.route("/payments/<int:id>",methods=["GET","PATCH","DELETE"])
def payment_by_id(id):
    try:
        found_payment=Payments.query.filter_by(id=id).first()
        if found_payment:
            if request.method=="GET":
                return make_response(found_payment.to_dict(),200)
            
            elif request.method=="PATCH":
                data=request.json
                required=["title", "tenant_id", "paymentamount", "leaseagreement_id", "paymentmethod", "property_id", "payment_date"]
                if not isinstance(data,dict):
                    return make_response(jsonify({"Message":"Datav toe nit allowed"}),400)
                for attr,values in data.items():
                    if attr in required:
                        tenant_id=data.get("tenant_id")
                        tenant=User.query.filter_by(id=tenant_id).first()
                        if not tenant:
                              return make_response({"Error":"User not found"},404)
                        leaseagreement_id=data.get("leaseagreement_id")
                        leaseagreement=LeaseAgreement.query.filter_by(id=leaseagreement_id).first()
                        if not leaseagreement:
                              return make_response({"Error":"leaseagreement not found"},404)
                        
                        property_id=data.get("property_id")
                        property=Property.query.filter_by(id=property_id).first()
                        if not property:
                              return make_response({"Error":"property not found"},404)
                        try:
                           payment_date = datetime.strptime(data["payment_date"], "%Y-%m-%d")
                        except ValueError:
                           return make_response(jsonify({'Error': "Invalid date format. Use YYYY-MM-DD."}), 400)
                        data.payment_date=payment_date
                        setattr(found_payment,attr,values)
                db.session.commit()
                return make_response(jsonify({"Message":f"payment updated suceessfully"}),200)
                # for attr in request.json:
                #     setattr(found_payment,attr,request.json[attr])
                #     db.session.add(found_payment)
                #     db.session.commit()
                #     return make_response({"Message":f"Paymeent updated successfully"},200)
            
            elif request.method=="DELETE":
                db.session.delete(found_payment)
                db.session.commit()
                return make_response({"Message":f"Payment deleted successfully" },200)
        else:
            return make_response({"Error":"Payeent not found"},404)
    except Exception as exc:
        return make_response({"Error":str(exc)})
    
    # Route for handling operations for payments
@app.route("/properties",methods=["GET","POST"])
def get_all_properties():
    try:
        if request.method=="GET":
            all_payments=[my_property.to_dict() for my_property in Property.query.all()]
            return make_response(jsonify(all_payments),200)
        elif request.method=="POST":
            data=request.json    
            required=["landlord_id","description","status","bedrooms","price","image","size","location","contact"]
               
            if not all(key in data for key in required):
                return make_response(jsonify({'Error': "Missing required fields"}), 400)
            tenant=User.query.filter_by(id=data["landlord_id"])
            if not tenant:
                return make_response({"Message":f"Tenant not found"},401)
                     
            
            new_property=Property(
                landlord_id=data["landlord_id"],
                description=data["description"],
                status=data["status"],
                bedrooms=data["bedrooms"],
                price=data["price"],
                image=data["image"],
                size=data["size"],
                location=data["location"] ,
                contact=data["contact"]               
            )
            db.session.add(new_property)
            db.session.commit()
            return make_response({"Message":f"Payment {new_property.description} created successfully"},201)
    except Exception as exc:
        return make_response({"Message":str(exc)},500)
# Route for performing operatonson property by id
@app.route("/properties/<int:id>",methods=["GET","PATCH","DELETE"])
def properties_by_id(id):
    try:
        found_property=Property.query.filter_by(id=id).first()
        if found_property:
            if request.method=="GET":
                return make_response(found_property.to_dict(),200)
            
            elif request.method=="PATCH":
                data=request.json
                if not isinstance(data,dict):
                    return make_response(jsonify({"Message":"Data type not allowed"}),415)
                required=["landlord_id","description","status","bedrooms","price","image","size","location","contact"]
                for attr,values in data.items():
                    if attr in required:
                        landlord_id=data["landlord_id"]
                        landlord=User.query.filter_by(id=landlord_id).first()
                        if not landlord:
                            return make_response(jsonify({"Message":"landlord not found"}))
                        setattr(found_property,attr,values)
                db.session.commit()
                return make_response(jsonify({"Message":"Property updated successfully"}),200)
                # for attr in request.json:
                #     setattr(found_property,attr,request.json[attr])
                #     db.session.add(found_property)
                #     db.session.commit()
                #     return make_response({"Message":f"{found_property.location} updated successfully"},200)
            
            elif request.method=="DELETE":
                db.session.delete(found_property)
                db.session.commit()
                return make_response({"Message":f"Property deleted successfully" },200)
        else:
            return make_response({"Error":"Property not found"},404)
    except Exception as exc:
        return make_response({"Error":str(exc)}) 
# Function to handel CRUD operations fo leaseagreements
@app.route("/lease_agreements",methods=["GET","POST"])
def get_all_lease_agreements():
    try:
        if request.method=="GET":
            all_payments=[lease_agreent.to_dict() for lease_agreent in LeaseAgreement.query.all()]
            return make_response(jsonify(all_payments),200)
        elif request.method=="POST":
            data=request.json     
            required=["username","role","startdate","enddate","tenant_id","rentamount","property_id"]
       
            if not all(key in data for key in required):
                return make_response(jsonify({'Error': "Missing required fields"}), 400)
            tenant=User.query.filter_by(id=data["tenant_id"])
            if not tenant:
                return make_response(jsonify({"Message":f"Tenant not found"}),401)

            property=Property.query.filter_by(id=data["property_id"])
            if not property:
                return make_response(jsonify({"Message":f"Property not found"}),401)       
            try:
                startdate = datetime.strptime(data["startdate"], "%Y-%m-%d")
            except ValueError:
                return make_response(jsonify({'Error': "Invalid date format. Use YYYY-MM-DD."}), 400)
            
            try:
                enddate = datetime.strptime(data["enddate"], "%Y-%m-%d")
            except ValueError:
                return make_response(jsonify({'Error': "Invalid date format. Use YYYY-MM-DD."}), 400)
            
            new_lease_agreement=LeaseAgreement(
                username=data["username"],
                role=data["role"],
                startdate=startdate,
                enddate=enddate,
                tenant_id=data["tenant_id"],
                rentamount=data["rentamount"],
                property_id=data["property_id"],
                            
            )
            db.session.add(new_lease_agreement)
            db.session.commit()
            return make_response({"Message":f"Payment {new_lease_agreement.username} created successfully"},201)
    except Exception as exc:
        return make_response({"Message":str(exc)},500)
# Route for performing operatonson property by id
@app.route("/lease_agreements/<int:id>",methods=["GET","PATCH","DELETE"])
def lease_agreements_by_id(id):
    try:
        found_lease_agreement=LeaseAgreement.query.filter_by(id=id).first()
        if found_lease_agreement:
            if request.method=="GET":
                return make_response(found_lease_agreement.to_dict(),200)
            
            elif request.method=="PATCH":
                        data=request.json
                        if not isinstance(data,dict):
                            return make_response(jsonify({"Message":"Data type not allowed"}),415)
                        required=["username","role","startdate","enddate","tenant_id","rentamount","property_id"]
               
                        tenant_id=data["tenant_id"]
                        tenant =User.query.filter_by(id=tenant_id).first()
                        if not tenant:
                            return make_response({"Error":"Tenant not found"},404)                        
                        
                        property=Property.query.filter_by(id=data["property_id"]).first()
                        if not property:
                            return make_response({"Error":"property not found"},404)
                        
                        try:
                          startdate= datetime.strptime(data["startdate"], "%Y-%m-%d")
                        except ValueError:
                           return make_response(jsonify({'Error': "Invalid date format. Use YYYY-MM-DD."}), 400)
                        
                        try:
                          enddate= datetime.strptime(data["enddate"], "%Y-%m-%d")
                        except ValueError:
                           return make_response(jsonify({'Error': "Invalid date format. Use YYYY-MM-DD."}), 400)
                        for attr,values in data.items():
                            if attr in required:
                                setattr(found_lease_agreement,attr,values)
                        db.session.commit()
                        return make_response(jsonify({"Message":"Lease agreement updated successfully"}),200)
                # for attr in request.json:
                #     setattr(found_lease_agreement,attr,request.json[attr])
                #     db.session.add(found_lease_agreement)
                #     db.session.commit()
                #     return make_response({"Message":f"{found_lease_agreement.username} updated successfully"},200)
            
            elif request.method=="DELETE":
                db.session.delete(found_lease_agreement)
                db.session.commit()
                return make_response({"Message":f"lease_Agreement deleted successfully" },200)
        else:
            return make_response({"Error":"Lease Agreement not found"},404)
    except Exception as exc:
        return make_response({"Error":str(exc)}) 
if __name__ == '__main__':
    app.run(port=5555, debug=True)