import requests
from requests.auth import HTTPBasicAuth
import base64
import datetime

# Daraja API credentials
consumer_key = '***REMOVED***'
consumer_secret = '***REMOVED***'
shortcode = '174379'
lipa_na_mpesa_online_passkey = '***REMOVED***'
lipa_na_mpesa_online_url = 'https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest' 

def get_mpesa_access_token():
    api_url = 'https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials'
    response = requests.get(api_url, auth=HTTPBasicAuth(consumer_key, consumer_secret))
    json_response = response.json()
    return json_response['access_token']

def lipa_na_mpesa_online(phone_number, amount, account_reference, transaction_desc):
    access_token = get_mpesa_access_token()
    timestamp = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    password = base64.b64encode(f'{shortcode}{lipa_na_mpesa_online_passkey}{timestamp}'.encode()).decode('utf-8')
    
    headers = {
        'Authorization': f'Bearer {access_token}'
    }
    
    payload = {
        'BusinessShortCode': shortcode,
        'Password': password,
        'Timestamp': timestamp,
        'TransactionType': 'CustomerPayBillOnline',
        'Amount': amount,
        'PartyA': phone_number,
        'PartyB': shortcode,
        'PhoneNumber': phone_number,
        'CallBackURL': 'https://yourcallbackurl.com/callback',
        'AccountReference': account_reference,
        'TransactionDesc': transaction_desc
    }
    
    response = requests.post(lipa_na_mpesa_online_url, json=payload, headers=headers)
    return response.json()
