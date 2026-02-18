from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import json

app = Flask(__name__)
app.secret_key = 'medcare_india_2024_secret'

# Mock user database
users_db = {
    "demo@medcare.in": {"password": "demo123", "name": "Demo User", "phone": "+91 98765 43210"}
}

# Products database
products = [
    {"id": 1,  "name": "First Aid Kit Pro",          "category": "emergency",  "price": 899,  "discount": 30, "rating": 4.8, "stock": 50,  "desc": "Complete 100-piece emergency kit for home & travel",
     "image": "https://images.unsplash.com/photo-1603398938378-e54eab446dde?w=400&q=80&fit=crop"},
    {"id": 2,  "name": "Bandage Roll (6-pack)",       "category": "wound",      "price": 249,  "discount": 20, "rating": 4.6, "stock": 120, "desc": "Medical grade elastic bandages, various sizes",
     "image": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=400&q=80&fit=crop"},
    {"id": 3,  "name": "Digital BP Monitor",          "category": "monitoring", "price": 1499, "discount": 15, "rating": 4.7, "stock": 30,  "desc": "Automatic blood pressure & pulse monitor",
     "image": "https://images.unsplash.com/photo-1559757175-0eb30cd8c063?w=400&q=80&fit=crop"},
    {"id": 4,  "name": "Antiseptic Spray 200ml",      "category": "wound",      "price": 199,  "discount": 25, "rating": 4.5, "stock": 200, "desc": "Fast-acting wound antiseptic spray",
     "image": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=400&q=80&fit=crop&crop=right"},
    {"id": 5,  "name": "Pulse Oximeter",              "category": "monitoring", "price": 799,  "discount": 20, "rating": 4.9, "stock": 45,  "desc": "Fingertip SpO2 & heart rate monitor",
     "image": "https://images.unsplash.com/photo-1631217868264-e5b90bb7e133?w=400&q=80&fit=crop"},
    {"id": 6,  "name": "Fracture Support Splint",     "category": "emergency",  "price": 649,  "discount": 35, "rating": 4.4, "stock": 60,  "desc": "Adjustable arm/leg splint for fractures",
     "image": "https://images.unsplash.com/photo-1583947215259-38e31be8751f?w=400&q=80&fit=crop"},
    {"id": 7,  "name": "CPR Face Shield",             "category": "emergency",  "price": 149,  "discount": 40, "rating": 4.3, "stock": 300, "desc": "Disposable CPR barrier face shield",
     "image": "https://images.unsplash.com/photo-1609840114035-3c981b782dfe?w=400&q=80&fit=crop"},
    {"id": 8,  "name": "Ice Pack (reusable)",         "category": "pain",       "price": 349,  "discount": 10, "rating": 4.6, "stock": 80,  "desc": "Instant cold therapy for sprains & swelling",
     "image": "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?w=400&q=80&fit=crop&crop=bottom"},
    {"id": 9,  "name": "Paracetamol 650mg (10 tab)", "category": "medicine",   "price": 28,   "discount": 5,  "rating": 4.7, "stock": 500, "desc": "Fast relief from fever & mild pain",
     "image": "https://images.unsplash.com/photo-1550572017-edd951b55104?w=400&q=80&fit=crop"},
    {"id": 10, "name": "ORS Sachets (10-pack)",       "category": "medicine",   "price": 89,   "discount": 15, "rating": 4.8, "stock": 400, "desc": "Oral rehydration salts for dehydration",
     "image": "https://images.unsplash.com/photo-1587854692152-cbe660dbde88?w=400&q=80&fit=crop"},
    {"id": 11, "name": "Thermometer Digital",         "category": "monitoring", "price": 299,  "discount": 20, "rating": 4.7, "stock": 150, "desc": "Accurate digital thermometer, 10-sec reading",
     "image": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=400&q=80&fit=crop&crop=left"},
    {"id": 12, "name": "Trauma Wound Dressing",       "category": "wound",      "price": 499,  "discount": 30, "rating": 4.5, "stock": 90,  "desc": "Haemostatic trauma dressing for deep wounds",
     "image": "https://images.unsplash.com/photo-1603398938378-e54eab446dde?w=400&q=80&fit=crop&crop=bottom"},

    # ── Additional Products ──
    {"id": 13, "name": "Surgical Gloves (50-pack)",    "category": "emergency",  "price": 349,  "discount": 20, "rating": 4.7, "stock": 200, "desc": "Disposable latex-free examination gloves, sterile",
     "image": "https://images.unsplash.com/photo-1584820927498-cfe5211fd8bf?w=400&q=80&fit=crop"},
    {"id": 14, "name": "Neck Cervical Collar",         "category": "emergency",  "price": 599,  "discount": 25, "rating": 4.5, "stock": 40,  "desc": "Adjustable foam cervical collar for neck injuries",
     "image": "https://images.unsplash.com/photo-1559757175-0eb30cd8c063?w=400&q=80&fit=crop&crop=top"},
    {"id": 15, "name": "Glucometer Kit",               "category": "monitoring", "price": 1299, "discount": 18, "rating": 4.8, "stock": 55,  "desc": "Blood sugar testing device with 25 strips included",
     "image": "https://images.unsplash.com/photo-1631217868264-e5b90bb7e133?w=400&q=80&fit=crop&crop=top"},
    {"id": 16, "name": "Betadine Solution 100ml",      "category": "wound",      "price": 89,   "discount": 10, "rating": 4.6, "stock": 300, "desc": "Povidone-iodine antiseptic solution for wound care",
     "image": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=400&q=80&fit=crop&crop=center"},
    {"id": 17, "name": "Gauze Pads (20-pack)",         "category": "wound",      "price": 149,  "discount": 15, "rating": 4.5, "stock": 250, "desc": "Sterile non-woven gauze pads for wound dressing",
     "image": "https://images.unsplash.com/photo-1583947215259-38e31be8751f?w=400&q=80&fit=crop&crop=top"},
    {"id": 18, "name": "Nebulizer Machine",            "category": "monitoring", "price": 2499, "discount": 20, "rating": 4.7, "stock": 20,  "desc": "Compressor nebulizer for asthma & respiratory relief",
     "image": "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?w=400&q=80&fit=crop&crop=top"},
    {"id": 19, "name": "Ibuprofen 400mg (15 tab)",     "category": "medicine",   "price": 35,   "discount": 5,  "rating": 4.6, "stock": 600, "desc": "Anti-inflammatory pain & fever relief tablets",
     "image": "https://images.unsplash.com/photo-1550572017-edd951b55104?w=400&q=80&fit=crop&crop=top"},
    {"id": 20, "name": "Cetirizine 10mg (10 tab)",     "category": "medicine",   "price": 22,   "discount": 5,  "rating": 4.5, "stock": 700, "desc": "Antihistamine for allergy & cold relief",
     "image": "https://images.unsplash.com/photo-1587854692152-cbe660dbde88?w=400&q=80&fit=crop&crop=top"},
    {"id": 21, "name": "Antacid Syrup 170ml",          "category": "medicine",   "price": 79,   "discount": 10, "rating": 4.4, "stock": 400, "desc": "Fast relief from acidity, heartburn & indigestion",
     "image": "https://images.unsplash.com/photo-1550572017-edd951b55104?w=400&q=80&fit=crop&crop=bottom"},
    {"id": 22, "name": "Knee Support Brace",           "category": "pain",       "price": 799,  "discount": 20, "rating": 4.7, "stock": 65,  "desc": "Neoprene knee compression wrap for pain & swelling",
     "image": "https://images.unsplash.com/photo-1583947215259-38e31be8751f?w=400&q=80&fit=crop&crop=bottom"},
    {"id": 23, "name": "Hot Water Bag",                "category": "pain",       "price": 299,  "discount": 10, "rating": 4.5, "stock": 100, "desc": "Rubber hot water bottle for muscle & joint pain",
     "image": "https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?w=400&q=80&fit=crop&crop=center"},
    {"id": 24, "name": "Vitamin C 500mg (30 tab)",     "category": "medicine",   "price": 149,  "discount": 15, "rating": 4.8, "stock": 500, "desc": "Immunity booster with Vitamin C & Zinc",
     "image": "https://images.unsplash.com/photo-1550572017-edd951b55104?w=400&q=80&fit=crop&crop=right"},
]

cart = []

@app.route('/')
def home():
    return render_template('home.html', user=session.get('user'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        if email in users_db and users_db[email]['password'] == password:
            session['user'] = {'email': email, 'name': users_db[email]['name']}
            flash('Welcome back, ' + users_db[email]['name'] + '!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Invalid email or password.', 'error')
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        password = request.form.get('password')
        if email in users_db:
            flash('Email already registered.', 'error')
        else:
            users_db[email] = {'password': password, 'name': name, 'phone': phone}
            session['user'] = {'email': email, 'name': name}
            flash('Account created! Welcome to MedCare, ' + name + '!', 'success')
            return redirect(url_for('home'))
    return render_template('signup.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully.', 'success')
    return redirect(url_for('home'))

@app.route('/services')
def services():
    return render_template('services.html', user=session.get('user'))

@app.route('/emergency')
def emergency():
    return render_template('emergency.html', user=session.get('user'))

@app.route('/shop')
def shop():
    category = request.args.get('category', 'all')
    if category == 'all':
        filtered = products
    else:
        filtered = [p for p in products if p['category'] == category]
    return render_template('shop.html', products=filtered, category=category, user=session.get('user'))

@app.route('/add_to_cart/<int:product_id>', methods=['POST'])
def add_to_cart(product_id):
    global cart
    product = next((p for p in products if p['id'] == product_id), None)
    if product:
        existing = next((item for item in cart if item['id'] == product_id), None)
        if existing:
            existing['qty'] += 1
        else:
            cart.append({**product, 'qty': 1})
        return jsonify({'success': True, 'cart_count': sum(i['qty'] for i in cart)})
    return jsonify({'success': False})

@app.route('/cart')
def view_cart():
    total = sum(p['price'] * (1 - p['discount']/100) * p['qty'] for p in cart)
    return render_template('cart.html', cart=cart, total=round(total, 2), user=session.get('user'))

@app.route('/remove_from_cart/<int:product_id>', methods=['POST'])
def remove_from_cart(product_id):
    global cart
    cart = [item for item in cart if item['id'] != product_id]
    return redirect(url_for('view_cart'))

@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if not session.get('user'):
        flash('Please sign in to checkout.', 'error')
        return redirect(url_for('login'))
    if request.method == 'POST':
        global cart
        cart = []
        flash('Order placed successfully! Your medicines will arrive within 2 hours.', 'success')
        return redirect(url_for('home'))
    total = sum(p['price'] * (1 - p['discount']/100) * p['qty'] for p in cart)
    return render_template('checkout.html', cart=cart, total=round(total, 2), user=session.get('user'))

@app.route('/contact')
def contact():
    return render_template('contact.html', user=session.get('user'))

@app.route('/call_ambulance', methods=['POST'])
def call_ambulance():
    data = request.get_json()
    return jsonify({
        'success': True,
        'message': 'Emergency alert sent! Ambulance dispatched.',
        'eta': '8-12 minutes',
        'tracking_id': 'AMB-2024-' + str(hash(str(data)) % 10000).zfill(4)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)