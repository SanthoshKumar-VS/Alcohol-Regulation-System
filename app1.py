from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId
import json
from datetime import datetime
import os
import PyPDF2
import io
import smtplib
from email.mime.text import MIMEText
import random
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = os.urandom(24)

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['alcohol_regulation']
users_collection = db['users']
shop_owners_collection = db['shop_owners']  # New collection for shop owners

# Email configuration
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
EMAIL_ADDRESS = "pvsk435@gmail.com"
EMAIL_PASSWORD = "vrjqkmcejzhmyxrn"

# Initialize database with sample data if empty
def init_db():
    if users_collection.count_documents({}) == 0:
        sample_users = [
            {
                'name': 'Praveen',
                'id': '1234',
                'bloodGroup': 'O+',
                'phoneNumber': '125678938980',
                'age': '25',
                'state': 'Tamil Nadu',
                'photo': 'https://img.etimg.com/thumb/msid-75194748,width-640,height-480,imgsize-300190,resizemode-4/anchor-beard.jpg',
                'consumption': {
                    'jan': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'feb': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'mar': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'apr': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'may': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jun': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jul': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'aug': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'sep': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'}
                },
                'prescriptionApproved': False
            },
            {
                'name': 'Jane Smith',
                'id': '5678',
                'bloodGroup': 'A-',
                'phoneNumber': '258702547109',
                'age': '65',
                'state': 'Tamil Nadu',
                'photo': 'https://a.espncdn.com/combiner/i?img=/i/headshots/soccer/players/full/285629.png&w=350&h=254',
                'consumption': {
                    'jan': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'feb': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'mar': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'apr': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'may': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jun': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jul': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'aug': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'sep': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'}
                },
                'prescriptionApproved': False
            },
            {
                'name': 'Jon',
                'id': '5588',
                'bloodGroup': 'B-',
                'phoneNumber': '782277774451',
                'age': '30',
                'state': 'Tamil Nadu',
                'photo': 'https://media.istockphoto.com/id/1392990621/photo/smart-handsome-positive-indian-or-arabian-guy-with-glasses-in-casual-wear-student-or.jpg?s=2048x2048&w=is&k=20&c=FYklnJ34SEXccfiXVE0RYv22ie1HhcCePUTv7T0PCS8=',
                'consumption': {
                    'jan': {'w1': '极', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'feb': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'mar': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'apr': {'w1': '0', 'w2': '0', 'w3': '极', 'w4': '0'},
                    'may': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jun': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jul': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'aug': {'w极': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'sep': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'}
                },
                'prescriptionApproved': False
            },
            {
                'name': 'Santhosh',
                'id': '338',
                'bloodGroup': 'A+',
                'phoneNumber': '985728301830',
                'age': '62',
                'state': 'Tamil Nadu',
                'photo': 'https://www.travelvisapro.com/wp-content/uploads/2023/05/Facial-Hair-in-Passport-Photo.jpg',
                'consumption': {
                    'jan': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'feb': {'w1': '0', 'w2': '0', 'w3': '0', '极': '0'},
                    'mar': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'apr': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'may': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jun': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jul': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'aug': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'sep': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'}
                },
                'prescriptionApproved': False
            },
            {
                'name': 'Rafael',
                'id': '318',
                'bloodGroup': 'B+',
                'phoneNumber': '987654321234',
                'age': '23',
                'state': 'Tamil Nadu',
                'photo': 'https://i.shgcdn.com/8fec0c30-2420-4a45-9ceb-042a337e16d7/-/format/auto/-/preview/3000x3000/-/quality/lighter/',
                'consumption': {
                    'jan': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'feb': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'mar': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'apr': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'may': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jun': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jul': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'aug': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'sep': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'}
                },
                'prescriptionApproved': False
            },
            {
                'name': 'Murali',
                'id': '291',
                'bloodGroup': 'A-',
                'phoneNumber': '987865342457',
                'age': '20',
                'state': 'Tamil Nadu',
                'photo': 'https://png.pngtree.com/png-vector/20230928/ourmid/pngtree-young-indian-man-png-image_10149659.png',
                'consumption': {
                    'jan': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'feb': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'mar': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'apr': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'may': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jun': {'w1': '0', 'w2': '0', '极': '0', 'w4': '0'},
                    'jul': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'aug': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'sep': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'}
                },
                'prescriptionApproved': False
            },
            {
                'name': 'Rajesh',
                'id': '325',
                'bloodGroup': 'B+',
                'phoneNumber': '345654345678',
                'age': '27',
                'state': 'Tamil Nadu',
                'photo': 'https://i.pinimg.com/474x/84/fb/3b/84fb3b82c7de88656e6ea770bec71b3e.jpg',
                'consum极': {
                    'jan': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'feb': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'mar': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'apr': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'may': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jun': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jul': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'aug': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'sep': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'}
                },
                'prescriptionApproved': False
            },
            {
                'name': 'Naren',
                'id': '295',
                'bloodGroup': 'O+',
                'phoneNumber': '345610986327',
                'age': '16',
                'state': 'Tamil Nadu',
                'photo': 'https://media.istockphoto.com/id/1336063208/photo/single-portrait-of-smiling-confident-male-student-teenager-looking-at-camera-in-library.jpg?s=612x612&w=0&k=20&c=w9SCRRCFa-Li82fmZotJzHdGGWXBVN7FgfBCD5NK7ic=',
                'consumption': {
                    'jan': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'feb': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'mar': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'apr': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'may': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jun': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'jul': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'},
                    'aug': {'w1': '3', 'w2': '3', 'w3': '0', 'w4': '2'},
                    'sep': {'w1': '0', 'w2': '0', 'w3': '0', 'w4': '0'}
                },
                'prescriptionApproved': False
            }
        ]
        
        users_collection.insert_many(sample_users)
        print("Sample data inserted into MongoDB")  
    
    # Initialize shop_owners collection with predefined license data
    if shop_owners_collection.count_documents({}) == 0:
        # Create a separate collection for shop owners with license information
        shop_owners_collection.insert_one({
            'type': 'license_data',
            'locations': {
                'tamil_nadu': {
                    'cities': ['Chennai', 'Coimbatore', 'Madurai', 'Trichy'],
                    'regions': {
                        'Chennai': ['North Chennai', 'South Chennai', 'Central Chennai'],
                        'Coimbatore': ['North Coimbatore', 'South Coimbatore'],
                        'Madurai': ['North Madurai', 'South Madurai'],
                        'Trichy': ['North Trichy', 'South Trichy']
                    },
                    'tasmacs': {
                        'North Chennai': ['TASMAC 001', 'TASMAC 002', 'TASMAC 003'],
                        'South Chennai': ['TASMAC 004', 'TASMAC 005'],
                        'Central Chennai': ['TASMAC 006', 'TASMAC 007'],
                        'North Coimbatore': ['TASMAC 008', 'TASMAC 009'],
                        'South Coimbatore': ['TASMAC 010', 'TASMAC 011'],
                        'North Madurai': ['TASMAC 012', 'TASMAC 013'],
                        'South Madurai': ['TASMAC 014', 'TASMAC 015'],
                        'North Trichy': ['TASMAC 016', 'TASMAC 017'],
                        'South Trichy': ['TASMAC 018', 'TASMAC 019']
                    },
                    'license_numbers': {
                        'TASMAC 001': 'TN01CN001',
                        'TASMAC 002': 'TN01CN002',
                        'TASMAC 003': 'TN01CN003',
                        'TASMAC 004': 'TN01CN004',
                        'TASMAC 005': 'TN01CN005',
                        'TASMAC 006': 'TN01CN006',
                        'TASMAC 007': 'TN01CN007',
                        'TASMAC 008': 'TN01CB008',
                        'TASMAC 009': 'TN01CB009',
                        'TASMAC 010': 'TN01CB010',
                        'TASMAC 011': 'TN01CB011',
                        'TASMAC 012': 'TN01MD012',
                        'TASMAC 013': 'TN01MD013',
                        'TASMAC 014': 'TN01MD014',
                        'TASMAC 015': 'TN01MD015',
                        'TASMAC 016': 'TN01TC016',
                        'TASMAC 017': 'TN01TC017',
                        'TASMAC 018': 'TN01TC018',
                        'TASMAC 019': 'TN01TC019'
                    }
                }
            }
        })
        print("Shop owners license data inserted into MongoDB")

def extract_pdf_text(file):
    """Extract text content from PDF file"""
    try:
        file.seek(0)
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        raise Exception(f"Failed to extract PDF text: {str(e)}")

def analyze_prescription_content(content):
    """Analyze prescription content to determine approval status"""
    content_lower = content.lower()
    
    positive_indicators = [
        "good health condition", "no contraindications", "normal liver function",
        "blood pressure within normal range", "approved for moderate alcohol consumption",
        "cleared for alcohol consumption", "healthy liver", "no medical restrictions"
    ]
    
    negative_indicators = [
        "elevated liver enzymes", "liver dysfunction", "hypertension", "high blood pressure",
        "medication contraindicated", "not recommended for alcohol", "alcohol consumption may worsen",
        "avoid alcohol", "liver disease", "cardiac issues", "diabetes complications"
    ]
    
    positive_count = sum(1 for indicator in positive_indicators if indicator in content_lower)
    negative_count = sum(1 for indicator in negative_indicators if indicator in content_lower)
    
    if positive_count > 0 and negative_count == 0:
        return True
    elif positive_count > negative_count and negative_count <= 1:
        return True
    else:
        return False

# Forgot Password Routes
@app.route('/forgot-password')
def forgot_password():
    return render_template('forgot-password.html')

@app.route('/send-otp', methods=['POST'])
def send_otp():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'success': False, 'message': 'No data received'})
            
        email = data.get('email')
        if not email:
            return jsonify({'success': False, 'message': 'Email is required'})
        
        # Check if email already exists in shop owners
        user = shop_owners_collection.find_one({'email': email})
        if user:
            return jsonify({'success': False, 'message': 'Email already registered. Please login.'})
        
        # Generate OTP
        otp = str(random.randint(100000, 999999))
        
        # Store OTP in session with expiration
        session['otp'] = otp
        session['otp_email'] = email
        session['otp_expiry'] = (datetime.now() + timedelta(minutes=10)).isoformat()
        
        # Send OTP via email
        try:
            msg = MIMEText(f'Your OTP for TASMAC registration is: {otp}. This OTP is valid for 10 minutes.')
            msg['Subject'] = 'TASMAC Registration OTP'
            msg['From'] = EMAIL_ADDRESS
            msg['To'] = email
            
            with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
                server.starttls()
                server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
                server.send_message(msg)
            
            print(f"OTP {otp} sent to {email}")
            return jsonify({'success': True, 'message': 'OTP sent successfully'})
            
        except Exception as e:
            print(f"Email error: {str(e)}")
            return jsonify({'success': False, 'message': f'Failed to send OTP: {str(e)}'})
            
    except Exception as e:
        print(f"Server error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error occurred'})

@app.route('/verify-otp')
def verify_otp():
    email = session.get('otp_email')
    if not email:
        return redirect('/forgot-password')
    return render_template('verify-otp.html', email=email)

@app.route('/validate-otp', methods=['POST'])
def validate_otp():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'success': False, 'message': 'No data received'})
            
        user_otp = data.get('otp')
        if not user_otp:
            return jsonify({'success': False, 'message': 'OTP is required'})
        
        stored_otp = session.get('otp')
        expiry = session.get('otp_expiry')
        
        print(f"Received OTP: {user_otp}, Stored OTP: {stored_otp}")
        
        if not stored_otp or not expiry:
            return jsonify({'success': False, 'message': 'OTP expired or not found'})
        
        if datetime.now() > datetime.fromisoformat(expiry):
            return jsonify({'success': False, 'message': 'OTP expired'})
        
        if user_otp == stored_otp:
            session['otp_verified'] = True
            return jsonify({'success': True, 'message': 'OTP verified successfully'})
        else:
            return jsonify({'success': False, 'message': 'Invalid OTP'})
            
    except Exception as e:
        print(f"OTP validation error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error occurred'})

@app.route('/register-license')
def register_license():
    if not session.get('otp_verified'):
        return redirect('/forgot-password')
    return render_template('register-license.html')

@app.route('/get-locations', methods=['GET'])
def get_locations():
    # Get locations data from shop_owners collection
    license_data = shop_owners_collection.find_one({'type': 'license_data'})
    if license_data and 'locations' in license_data:
        return jsonify(license_data['locations'])
    else:
        # Return default data if not found in database
        return jsonify({
            'tamil_nadu': {
                'cities': ['Chennai', 'Coimbatore', 'Madurai', 'Trichy'],
                'regions': {
                    'Chennai': ['North Chennai', 'South Chennai', 'Central Chennai'],
                    'Coimbatore': ['North Coimbatore', 'South Coimbatore'],
                    'Madurai': ['North Madurai', 'South Madurai'],
                    'Trichy': ['North Trichy', 'South Trichy']
                },
                'tasmacs': {
                    'North Chennai': ['TASMAC 001', 'TASMAC 002', 'TASMAC 003'],
                    'South Chennai': ['TASMAC 004', 'TASMAC 005'],
                    'Central Chennai': ['TASMAC 006', 'TASMAC 007'],
                    'North Coimbatore': ['TASMAC 008', 'TASMAC 009'],
                    'South Coimbatore': ['TASMAC 010', 'TASMAC 011'],
                    'North Madurai': ['TASMAC 012', 'TASMAC 013'],
                    'South Madurai': ['TASMAC 014', 'TASMAC 015'],
                    'North Trichy': ['TASMAC 016', 'TASMAC 017'],
                    'South Trichy': ['TASMAC 018', '极 TASMAC 019']
                },
                'license_numbers': {
                    'TASMAC 001': 'TN01CN001',
                    'TASMAC 002': 'TN01CN002',
                    'TASMAC 003': 'TN01CN003',
                    'TASMAC 004': 'TN01CN004',
                    'TASMAC 005': 'TN极01CN005',
                    'TASMAC 006': 'TN01CN006',
                    'TASMAC 007': 'TN01CN007',
                    'TASMAC 008': 'TN01CB008',
                    'TASMAC 009': 'TN01CB009',
                    'TASMAC 010': 'TN01CB010',
                    'TASMAC 011': 'TN01CB011',
                    'TASMAC 012': 'TN01MD012',
                    'TASMAC 013': 'TN01MD013',
                    'TASMAC 014': 'TN01MD014',
                    'TASMAC 015': 'TN01MD015',
                    'TASMAC 016': 'TN01TC016',
                    'TASMAC 017': 'TN01TC017',
                    'TASMAC 018': 'TN01TC018',
                    'TASMAC 019': 'TN01TC019'
                }
            }
        })

@app.route('/save-license', methods=['POST'])
def save_license():
    if not session.get('otp_verified'):
        return jsonify({'success': False, 'message': 'OTP not verified'})
    
    data = request.json
    email = session.get('otp_email')
    state = data.get('state')
    city = data.get('city')
    region = data.get('region')
    tasmac_name = data.get('tasmacName')
    password = data.get('password')
    
    # Get predefined license number
    locations_data = get_locations().get_json()
    license_number = locations_data[state]['license_numbers'].get(tasmac_name)
    
    if not license_number:
        return jsonify({'success': False, 'message': 'License number not found for selected TASMAC'})
    
    # Save shop owner to database
    shop_owner_data = {
        'email': email,
        'password': password,
        'license_number': license_number,
        'state': state,
        'city': city,
        'region': region,
        'tasmac_name': tasmac_name,
        'created_at': datetime.now()
    }
    
    try:
        shop_owners_collection.insert_one(shop_owner_data)
        
        # Clear session
        session.pop('otp', None)
        session.pop('otp_email', None)
        session.pop('otp_expiry', None)
        session.pop('otp_verified', None)
        
        return jsonify({'success': True, 'license_number': license_number})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Failed to save data: {str(e)}'})

# API Routes
@app.route('/api/user/<user_id>')
def get_user(user_id):
    user = users_collection.find_one({'id': user_id})
    if user:
        user['_id'] = str(user['_id'])
        return jsonify(user)
    return jsonify({'error': 'User not found'}), 404

@app.route('/api/user-by-license/<license_number>')
def get_user_by_license(license_number):
    # First check shop owners, then regular users
    user = shop_owners_collection.find_one({'license_number': license_number})
    if not user:
        user = users_collection.find_one({'license_number': license_number})
    
    if user:
        user['_id'] = str(user['_id'])
        return jsonify(user)
    return jsonify({'error': 'User not found'}), 404

@app.route('/api/user/<user_id>/update_consumption', methods=['POST'])
def update_consumption(user_id):
    data = request.json
    month = data.get('month')
    week = data.get('week')
    value = int(data.get('value', 0))
    
    user = users_collection.find_one({'id': user_id})
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    age = int(user['age'])
    if age < 18:
        return jsonify({'error': 'Cannot provide alcohol to underage person'}), 400
    
    if age >= 60 and not user.get('prescriptionApproved', False):
        return jsonify({'error': 'The person is above 60 and needs an approved medical prescription'}), 400
    
    month_data = user['consumption'][month]
    monthly_total = sum(int(month_data[w]) for w in ['w1', 'w2', 'w3', 'w4'])
    
    if monthly_total + value > 12:
        return jsonify({'error': 'Monthly limit exceeded. Cannot provide more alcohol'}), 400
    
    current_week_value = int(month_data[week])
    if current_week_value + value > 3:
        return jsonify({'error': 'Weekly limit exceeded. Cannot provide more alcohol'}), 400
    
    new_value = current_week_value + value
    update_query = {f'consumption.{month}.{week}': str(new_value)}
    
    users_collection.update_one({'id': user_id}, {'$set': update_query})
    
    updated_user = users_collection.find_one({'id': user_id})
    updated_user['_id'] = str(updated_user['_id'])
    return jsonify(updated_user)

@app.route('/api/user/<user_id>/prescription', methods=['POST'])
def update_prescription(user_id):
    if 'prescription_file' in request.files:
        file = request.files['prescription_file']
        if file and file.filename.endswith('.pdf'):
            try:
                pdf_content = extract_pdf_text(file)
                approved = analyze_prescription_content(pdf_content)
                
                users_collection.update_one(
                    {'id': user_id}, 
                    {'$set': {'prescriptionApproved': approved}}
                )
                
                user = users_collection.find_one({'id': user_id})
                user['_id'] = str(user['_id'])
                
                return jsonify({
                    'user': user,
                    'approved': approved,
                    'message': 'Prescription approved for moderate alcohol consumption' if approved else 'Prescription indicates health concerns - alcohol not recommended'
                })
                
            except Exception as e:
                return jsonify({'error': f'Error processing PDF: {str(e)}'}), 400
        else:
            return jsonify({'error': 'Please upload a valid PDF file'}), 400
    else:
        data = request.json
        approved = data.get('approved', False)
        
        users_collection.update_one(
            {'id': user_id}, 
            {'$set': {'prescriptionApproved': approved}}
        )
        
        user = users_collection.find_one({'id': user_id})
        user['_id'] = str(user['_id'])
        return jsonify(user)

# Serve pages
@app.route('/details')
def details():
    return render_template('details.html')

@app.route('/fingerprint')
def fingerprint():
    return render_template('fingerprint.html')

@app.route('/fingerprint.html')
def fingerprint_html():
    return render_template('fingerprint.html')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True, port=5000)