from flask import Flask, request, jsonify, session, render_template_string
import random
import string
import time
import os
import names
import requests
from functools import wraps

app = Flask(__name__)
app.secret_key = os.urandom(24)

# HTML Template (combined with the Flask app)
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Instagram Account Creator</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            width: 100%;
            max-width: 600px;
            padding: 40px;
        }

        .header {
            text-align: center;
            margin-bottom: 30px;
        }

        .header h1 {
            color: #333;
            font-size: 28px;
            margin-bottom: 10px;
        }

        .header p {
            color: #666;
            font-size: 14px;
        }

        .step {
            margin-bottom: 30px;
            padding: 20px;
            background: #f8f9fa;
            border-radius: 10px;
            border-left: 4px solid #667eea;
        }

        .step h3 {
            color: #333;
            margin-bottom: 15px;
            font-size: 18px;
        }

        .step h3 span {
            background: #667eea;
            color: white;
            width: 24px;
            height: 24px;
            display: inline-block;
            border-radius: 50%;
            text-align: center;
            line-height: 24px;
            font-size: 14px;
            margin-right: 10px;
        }

        .form-group {
            margin-bottom: 15px;
        }

        .form-group label {
            display: block;
            margin-bottom: 5px;
            color: #555;
            font-size: 14px;
            font-weight: 500;
        }

        .form-group input {
            width: 100%;
            padding: 12px 15px;
            border: 2px solid #e1e1e1;
            border-radius: 8px;
            font-size: 14px;
            transition: border-color 0.3s;
        }

        .form-group input:focus {
            outline: none;
            border-color: #667eea;
        }

        .btn {
            background: #667eea;
            color: white;
            border: none;
            padding: 12px 25px;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            width: 100%;
            transition: background 0.3s;
            margin-bottom: 10px;
        }

        .btn:hover {
            background: #5a67d8;
        }

        .btn:disabled {
            background: #ccc;
            cursor: not-allowed;
        }

        .btn-small {
            background: #48bb78;
            padding: 10px 20px;
            font-size: 14px;
            width: auto;
            display: inline-block;
            margin-right: 10px;
        }

        .btn-small:hover {
            background: #38a169;
        }

        .btn-secondary {
            background: #718096;
        }

        .btn-secondary:hover {
            background: #4a5568;
        }

        .result {
            margin-top: 30px;
            padding: 20px;
            background: #1a202c;
            border-radius: 10px;
            color: #fff;
            display: none;
        }

        .result h3 {
            color: #48bb78;
            margin-bottom: 15px;
            font-size: 18px;
        }

        .result pre {
            background: #2d3748;
            padding: 15px;
            border-radius: 8px;
            overflow-x: auto;
            font-size: 12px;
            color: #a0aec0;
            margin-top: 15px;
            white-space: pre-wrap;
            word-wrap: break-word;
        }

        .result-item {
            margin-bottom: 10px;
            padding: 10px;
            background: #2d3748;
            border-radius: 5px;
            font-size: 13px;
        }

        .result-item strong {
            color: #667eea;
            display: inline-block;
            min-width: 100px;
        }

        .result-item span {
            color: #48bb78;
            word-break: break-all;
        }

        .loading {
            display: none;
            text-align: center;
            margin: 20px 0;
        }

        .loading::after {
            content: '';
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid #f3f3f3;
            border-top: 3px solid #667eea;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        .status {
            margin-top: 10px;
            padding: 10px;
            border-radius: 5px;
            font-size: 14px;
            display: none;
        }

        .status.success {
            background: #c6f6d5;
            color: #22543d;
            display: block;
        }

        .status.error {
            background: #fed7d7;
            color: #742a2a;
            display: block;
        }

        .button-group {
            display: flex;
            gap: 10px;
            margin-top: 15px;
        }

        .footer {
            text-align: center;
            margin-top: 20px;
            color: #999;
            font-size: 12px;
        }

        .copy-btn {
            background: #4a5568;
            color: white;
            border: none;
            padding: 8px 15px;
            border-radius: 5px;
            font-size: 12px;
            cursor: pointer;
            margin-top: 10px;
        }

        .copy-btn:hover {
            background: #2d3748;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📱 Instagram Account Creator</h1>
            <p>Create Instagram accounts automatically</p>
        </div>

        <!-- Step 1: Enter Email -->
        <div class="step" id="step1">
            <h3><span>1</span>Enter Your Email</h3>
            <div class="form-group">
                <label for="email">Email Address</label>
                <input type="email" id="email" placeholder="example@gmail.com" required>
            </div>
            <button class="btn" onclick="sendCode()" id="sendCodeBtn">Send Verification Code</button>
            <div class="loading" id="loading1"></div>
            <div class="status" id="status1"></div>
        </div>

        <!-- Step 2: Enter Code -->
        <div class="step" id="step2" style="display: none;">
            <h3><span>2</span>Enter Verification Code</h3>
            <div class="form-group">
                <label for="code">6-Digit Code</label>
                <input type="text" id="code" placeholder="123456" maxlength="6" pattern="[0-9]{6}" required>
            </div>
            <button class="btn" onclick="verifyAndCreate()" id="verifyBtn">Verify & Create Account</button>
            <div class="button-group">
                <button class="btn-small" onclick="resendCode()">Resend Code</button>
                <button class="btn-small btn-secondary" onclick="goBack()">Back</button>
            </div>
            <div class="loading" id="loading2"></div>
            <div class="status" id="status2"></div>
        </div>

        <!-- Result Section -->
        <div class="result" id="result">
            <h3>✅ Account Created Successfully!</h3>
            <div id="accountDetails"></div>
            <button class="copy-btn" onclick="copyToClipboard()">📋 Copy All Details</button>
            <button class="btn btn-small" onclick="resetForm()" style="margin-top: 15px;">Create Another Account</button>
        </div>

        <div class="footer">
            <p>© 2024 Instagram Account Creator API</p>
        </div>
    </div>

    <script>
        let currentEmail = '';
        let currentAccountDetails = null;

        async function sendCode() {
            const email = document.getElementById('email').value;
            
            if (!email || !email.includes('@')) {
                showStatus('status1', 'Please enter a valid email address', 'error');
                return;
            }

            currentEmail = email;
            
            document.getElementById('sendCodeBtn').disabled = true;
            document.getElementById('loading1').style.display = 'block';
            showStatus('status1', '', '');
            
            try {
                const response = await fetch('/send-code', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ email: email })
                });

                const data = await response.json();
                
                document.getElementById('loading1').style.display = 'none';
                
                if (data.success) {
                    showStatus('status1', '✅ Verification code sent! Check your email.', 'success');
                    
                    // Show step 2
                    document.getElementById('step1').style.display = 'none';
                    document.getElementById('step2').style.display = 'block';
                    
                    // Auto-focus code input
                    document.getElementById('code').focus();
                } else {
                    showStatus('status1', '❌ ' + (data.error || 'Failed to send code'), 'error');
                    document.getElementById('sendCodeBtn').disabled = false;
                }
            } catch (error) {
                console.error('Error:', error);
                document.getElementById('loading1').style.display = 'none';
                showStatus('status1', '❌ Network error. Please try again.', 'error');
                document.getElementById('sendCodeBtn').disabled = false;
            }
        }

        async function resendCode() {
            document.getElementById('verifyBtn').disabled = true;
            document.getElementById('loading2').style.display = 'block';
            showStatus('status2', '', '');
            
            try {
                const response = await fetch('/send-code', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ email: currentEmail })
                });

                const data = await response.json();
                
                document.getElementById('loading2').style.display = 'none';
                
                if (data.success) {
                    showStatus('status2', '✅ New code sent! Check your email.', 'success');
                } else {
                    showStatus('status2', '❌ ' + (data.error || 'Failed to resend code'), 'error');
                }
                
                document.getElementById('verifyBtn').disabled = false;
            } catch (error) {
                console.error('Error:', error);
                document.getElementById('loading2').style.display = 'none';
                showStatus('status2', '❌ Network error. Please try again.', 'error');
                document.getElementById('verifyBtn').disabled = false;
            }
        }

        async function verifyAndCreate() {
            const code = document.getElementById('code').value;
            
            if (!code || code.length !== 6 || !/^\\d+$/.test(code)) {
                showStatus('status2', 'Please enter a valid 6-digit code', 'error');
                return;
            }

            document.getElementById('verifyBtn').disabled = true;
            document.getElementById('loading2').style.display = 'block';
            showStatus('status2', '', '');
            
            try {
                const response = await fetch('/verify-code', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ 
                        email: currentEmail,
                        code: code 
                    })
                });

                const data = await response.json();
                
                document.getElementById('loading2').style.display = 'none';
                
                if (data.success) {
                    currentAccountDetails = data.account_details;
                    
                    // Hide step 2 and show results
                    document.getElementById('step2').style.display = 'none';
                    document.getElementById('result').style.display = 'block';
                    
                    // Display account details
                    displayAccountDetails(data.account_details);
                } else {
                    showStatus('status2', '❌ ' + (data.error || 'Verification failed'), 'error');
                    document.getElementById('verifyBtn').disabled = false;
                }
            } catch (error) {
                console.error('Error:', error);
                document.getElementById('loading2').style.display = 'none';
                showStatus('status2', '❌ Network error. Please try again.', 'error');
                document.getElementById('verifyBtn').disabled = false;
            }
        }

        function displayAccountDetails(details) {
            const container = document.getElementById('accountDetails');
            
            const detailsHTML = Object.entries(details).map(([key, value]) => `
                <div class="result-item">
                    <strong>${key}:</strong>
                    <span>${value}</span>
                </div>
            `).join('');
            
            container.innerHTML = detailsHTML + `
                <pre>{
    "UserName": "${details.UserName}",
    "PassWord": "${details.PassWord}",
    "Sessionid": "${details.Sessionid}",
    "Csrftoken": "${details.Csrftoken}",
    "Ds_user_id": "${details.Ds_user_id}",
    "Ig_did": "${details.Ig_did}",
    "Rur": "${details.Rur}",
    "Mid": "${details.Mid}",
    "Datr": "${details.Datr}"
}</pre>
            `;
        }

        function copyToClipboard() {
            if (!currentAccountDetails) return;
            
            const text = Object.entries(currentAccountDetails)
                .map(([key, value]) => `${key}: ${value}`)
                .join('\\n');
            
            navigator.clipboard.writeText(text).then(() => {
                alert('Account details copied to clipboard!');
            }).catch(() => {
                alert('Failed to copy. Please copy manually.');
            });
        }

        function goBack() {
            document.getElementById('step2').style.display = 'none';
            document.getElementById('step1').style.display = 'block';
            document.getElementById('code').value = '';
            document.getElementById('sendCodeBtn').disabled = false;
            document.getElementById('verifyBtn').disabled = false;
            showStatus('status2', '', '');
        }

        function resetForm() {
            document.getElementById('email').value = '';
            document.getElementById('code').value = '';
            document.getElementById('result').style.display = 'none';
            document.getElementById('step2').style.display = 'none';
            document.getElementById('step1').style.display = 'block';
            document.getElementById('sendCodeBtn').disabled = false;
            document.getElementById('verifyBtn').disabled = false;
            showStatus('status1', '', '');
            showStatus('status2', '', '');
            currentAccountDetails = null;
        }

        function showStatus(elementId, message, type) {
            const element = document.getElementById(elementId);
            element.textContent = message;
            element.className = 'status ' + type;
        }

        // Allow Enter key in inputs
        document.getElementById('email').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendCode();
            }
        });

        document.getElementById('code').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                verifyAndCreate();
            }
        });
    </script>
</body>
</html>
'''

# Colors (for console output only)
rd = '\033[00;31m'
gn = '\033[00;32m'
lgn = '\033[01;32m'
yw = '\033[01;33m'
lrd = '\033[01;31m'
be = '\033[94m'
pe = '\033[01;35m'
cn = '\033[00;36m'
k = '\033[90m'
g = '\033[38;5;130m'
true = f'{rd}[{lgn}+{rd}]{gn} '
false = f'{rd}[{lrd}-{rd}] '

proxies = None

def get_random_ipv4():
    return f"{random.randint(1,223)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(1,225)}"

def get_headers(Country, Language):
    while True:
        try:
            an_agent = f'Mozilla/5.0 (Linux; Android {random.randint(9,13)}; {"".join(random.choices(string.ascii_uppercase, k=3))}{random.randint(111,999)}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Mobile Safari/537.36'
            fake_ip = get_random_ipv4()

            res = requests.get("https://www.facebook.com/",
                               headers={'user-agent': 'Mozilla/5.0', 'X-Forwarded-For': fake_ip},
                               proxies=proxies, timeout=30)
            js_datr = res.text.split('["_js_datr","')[1].split('",')[0]

            r = requests.get('https://www.instagram.com/api/v1/web/accounts/login/ajax/',
                             headers={'user-agent': an_agent, 'X-Forwarded-For': get_random_ipv4()},
                             proxies=proxies, timeout=30).cookies

            headers1 = {
                'authority': 'www.instagram.com',
                'accept': 'text/html,application/xhtml+xml',
                'accept-language': f'{Language}-{Country},en-US;q=0.8,en;q=0.7',
                'cookie': f'dpr=3; csrftoken={r.get("csrftoken")}; mid={r.get("mid")}; ig_nrcb=1; ig_did={r.get("ig_did")}; datr={js_datr}',
                'user-agent': an_agent,
                'x-forwarded-for': get_random_ipv4()
            }

            response1 = requests.get('https://www.instagram.com/', headers=headers1, proxies=proxies, timeout=30)
            appid = response1.text.split('APP_ID":"')[1].split('"')[0]
            rollout = response1.text.split('rollout_hash":"')[1].split('"')[0]

            headers = {
                'authority': 'www.instagram.com',
                'accept': '*/*',
                'accept-language': f'{Language}-{Country},en-US;q=0.8,en;q=0.7',
                'content-type': 'application/x-www-form-urlencoded',
                'cookie': headers1['cookie'],
                'origin': 'https://www.instagram.com',
                'referer': 'https://www.instagram.com/accounts/signup/email/',
                'user-agent': an_agent,
                'x-csrftoken': r.get("csrftoken"),
                'x-ig-app-id': str(appid),
                'x-instagram-ajax': str(rollout),
                'x-web-device-id': r.get("ig_did"),
                'x-forwarded-for': get_random_ipv4()
            }

            return headers
        except Exception as E:
            print(f'{false}Error in Connection: {E}')
            continue

def Get_UserName(Headers, Name, Email):
    try:
        Headers = {**Headers, "referer": 'https://www.instagram.com/accounts/signup/birthday/'}
        Headers['x-forwarded-for'] = get_random_ipv4()

        data = {'email': Email, 'name': Name + str(random.randint(1, 99))}
        response = requests.post(
            'https://www.instagram.com/api/v1/web/accounts/username_suggestions/',
            headers=Headers, data=data, proxies=proxies, timeout=30
        )
        if 'status":"ok' in response.text:
            return random.choice(response.json()['suggestions'])
        else:
            return None
    except Exception as E:
        print(f'{false}Error in Set Username! {E}')
        return None

def Send_SMS(Headers, Email):
    try:
        Headers['x-forwarded-for'] = get_random_ipv4()
        mid = Headers['cookie'].split('mid=')[1].split(';')[0]
        data = {'device_id': mid, 'email': Email}
        response = requests.post(
            'https://www.instagram.com/api/v1/accounts/send_verify_email/',
            headers=Headers, data=data, proxies=proxies, timeout=30
        )
        return response.text
    except Exception as E:
        print(f'{false}Error In Send Code! {E}')
        return None

def Validate_Code(Headers, Email, Code):
    try:
        Headers = {**Headers, "referer": 'https://www.instagram.com/accounts/signup/emailConfirmation/'}
        Headers['x-forwarded-for'] = get_random_ipv4()

        mid = Headers['cookie'].split('mid=')[1].split(';')[0]
        data = {'code': Code, 'device_id': mid, 'email': Email}
        response = requests.post(
            'https://www.instagram.com/api/v1/accounts/check_confirmation_code/',
            headers=Headers, data=data, proxies=proxies, timeout=30
        )
        return response
    except Exception as E:
        print(f'{false}Invalid Code {E}')
        return None

def Create_Acc(Headers, Email, SignUpCode):
    try:
        firstname = names.get_first_name()
        UserName = Get_UserName(Headers, firstname, Email)
        if not UserName:
            return {"error": "Failed to generate username"}
        
        Password = firstname.strip() + '@' + str(random.randint(111, 999))

        Headers = {**Headers, "referer": 'https://www.instagram.com/accounts/signup/username/'}
        Headers['x-forwarded-for'] = get_random_ipv4()

        data = {
            'enc_password': f'#PWD_INSTAGRAM_BROWSER:0:{int(time.time())}:{Password}',
            'email': Email,
            'username': UserName,
            'first_name': firstname,
            'month': random.randint(1, 12),
            'day': random.randint(1, 28),
            'year': random.randint(1990, 2001),
            'client_id': Headers['cookie'].split('mid=')[1].split(';')[0],
            'tos_version': 'row',
            'force_sign_up_code': SignUpCode,
        }

        response = requests.post(
            'https://www.instagram.com/api/v1/web/accounts/web_create_ajax/',
            headers=Headers, data=data, proxies=proxies, timeout=30
        )
        
        if '"account_created":true' in response.text:
            result = {
                "success": True,
                "username": UserName,
                "password": Password,
                "sessionid": response.cookies.get('sessionid'),
                "csrftoken": response.cookies.get('csrftoken'),
                "ds_user_id": response.cookies.get('ds_user_id'),
                "ig_did": response.cookies.get('ig_did'),
                "rur": response.cookies.get('rur'),
                "mid": Headers['cookie'].split('mid=')[1].split(';')[0],
                "datr": Headers['cookie'].split('datr=')[1]
            }
            return result
        else:
            return {"error": f"Account not created! Response: {response.text}"}
    except Exception as E:
        return {"error": f"Error in Create Account! {E}"}

# API Endpoints
@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE)

@app.route('/send-code', methods=['POST'])
def send_code():
    """Send verification code to email"""
    data = request.get_json()
    email = data.get('email')
    
    if not email:
        return jsonify({"error": "Email is required"}), 400
    
    try:
        headers = get_headers('US', 'en')
        session['headers'] = headers
        session['email'] = email
        
        response = Send_SMS(headers, email)
        
        if response and 'email_sent":true' in response:
            return jsonify({
                "success": True,
                "message": "Verification code sent to your email",
                "note": "Check your email for the 6-digit code"
            })
        else:
            return jsonify({"error": "Failed to send verification code"}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/verify-code', methods=['POST'])
def verify_and_create():
    """Verify the code and create account"""
    data = request.get_json()
    email = data.get('email')
    code = data.get('code')
    
    if not email or not code:
        return jsonify({"error": "Email and code are required"}), 400
    
    try:
        headers = session.get('headers')
        if not headers:
            headers = get_headers('US', 'en')
        
        validation_response = Validate_Code(headers, email, code)
        
        if validation_response and 'status":"ok' in validation_response.text:
            signup_code = validation_response.json().get('signup_code')
            
            result = Create_Acc(headers, email, signup_code)
            
            if "error" in result:
                return jsonify(result), 400
            
            formatted_response = {
                "success": True,
                "message": "Account created successfully!",
                "account_details": {
                    "UserName": result["username"],
                    "PassWord": result["password"],
                    "Sessionid": result["sessionid"],
                    "Csrftoken": result["csrftoken"],
                    "Ds_user_id": result["ds_user_id"],
                    "Ig_did": result["ig_did"],
                    "Rur": result["rur"],
                    "Mid": result["mid"],
                    "Datr": result["datr"]
                }
            }
            
            # Print to console (for logging)
            print(f"""
{true}UserName: {result["username"]}
{true}PassWord: {result["password"]}
{true}Sessionid: {result["sessionid"]}
{true}Csrftoken: {result["csrftoken"]}
{true}Ds_user_id: {result["ds_user_id"]}
{true}Ig_did: {result["ig_did"]}
{true}Rur: {result["rur"]}
{true}Mid: {result["mid"]}
{true}Datr: {result["datr"]}""")
            
            return jsonify(formatted_response)
        else:
            error_msg = "Invalid verification code" 
            if validation_response:
                error_msg = f"Validation failed: {validation_response.text}"
            return jsonify({"error": error_msg}), 400
            
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200

# For Vercel serverless deployment
def handler(event, context):
    return app

# For local development
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)