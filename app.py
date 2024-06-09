
from flask import Flask, request
from flask_restful import Resource, Api
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from models.dbmodels import db, User, Staff, Property, Maintenance, LeaseAgreement, Payments, PropertyImage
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

db.init_app(app)
migrate = Migrate(app, db)
api = Api(app)

@app.route('/')
def home():
    return "Welcome to the property management system!"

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

if __name__ == '__main__':
    app.run(port=5555, debug=True)
