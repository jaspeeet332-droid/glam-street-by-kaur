from flask import Flask, render_template, request, redirect, url_for, session, flash
from pathlib import Path
from werkzeug.utils import secure_filename
import json, os

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'change-this-secret-before-deployment')
BASE = Path(__file__).parent
DATA = BASE / 'products.json'
IMG = BASE / 'static' / 'images'
IG_URL = 'https://www.instagram.com/glamstreet.by_kaur/'
DEFAULT = [
 {'id':1,'name':'Rose Bouquet','price':'499','description':'A thoughtful rose surprise, beautifully wrapped.','image':'','category':'Bouquets'},
 {'id':2,'name':'Chocolate Hamper','price':'799','description':'A sweet treat hamper for someone special.','image':'','category':'Hampers'},
 {'id':3,'name':'Birthday Hamper','price':'999','description':'Make their birthday extra memorable.','image':'','category':'Hampers'},
 {'id':4,'name':'Customized Gift Box','price':'599','description':'Starting price. Final price depends on customization.','image':'','category':'Gift Boxes'}
]
def load_products():
 if not DATA.exists(): DATA.write_text(json.dumps(DEFAULT, indent=2), encoding='utf-8')
 return json.loads(DATA.read_text(encoding='utf-8'))
def save_products(p): DATA.write_text(json.dumps(p, indent=2), encoding='utf-8')
@app.route('/')
def home():
 photos = sorted([p.name for p in IMG.iterdir() if p.suffix.lower() in ['.jpg','.jpeg','.png','.webp'] and p.name != 'logo.webp'])
 featured_names = ['Pastel Birthday Flower Bouquet', 'Luxury Chocolate & Beauty Hamper', 'Blush Pink Birthday Gift Box', 'Luxury Celebration Gift Hamper', 'Colourful Treats & Flower Bouquet', 'Yellow Rose & Chocolate Bouquet', 'Heart-Shaped Surprise Bouquet', 'Car Surprise Flower Decoration', 'Floral Bouquet Collection Chart', 'Car Surprise Floral Decoration', 'Car Boot Surprise Bouquet Set', 'Pink Car Surprise Bouquet', 'Pastel Pink Rose Bouquet', 'Luxury Pink Self-Care Hamper', 'Pink Beauty Gift Box', 'Car Surprise Flower Bouquet', 'Blush Pink Tulip Bouquet', 'Pink Floral Bouquet', 'Pink Luxury Gift Hamper', 'Sunflower & Daisy Bouquet', 'Burgundy Lily Bouquet', 'Pastel Tulip Bouquet', "Baby's Breath Flower Bouquet", 'Red Rose Luxury Bouquet', 'Red Rose Bouquet', 'Burgundy & White Lily Bouquet', 'Sunflower Gift Bouquet', 'Money & Sunflower Bouquet', 'Pink Rose Bouquet', 'White Rose Luxury Bouquet', 'Sunflower & Kraft Wrap Bouquet', 'Classic Sunflower Bouquet', 'Black & Gold Money Bouquet', 'Lavender Beauty Hamper', 'Mini Crochet Flower Bouquet', 'Pink Birthday Gift Hamper', 'Pastel Beauty Gift Hamper', 'Mini Self-Care Gift Set', 'Luxury Pink Gift Basket', 'Purple Balloon Birthday Surprise', 'Pink Birthday Celebration Hamper', 'Doll & Balloon Gift Set', 'Purple Heart Balloon Surprise', 'Red Heart Celebration Hamper', 'Red & White Rose Gift Box', 'Pink Rose Heart Bouquet', 'Purple Rose Gift Hamper', 'Floral Keepsake Gift Box', 'Mini Glow Cup Gift Set', 'Mini Treat Cup Collection', 'Cute Chocolate Treat Cups', 'Blue Self-Care Gift Hamper', 'Purple Luxury Birthday Hamper', 'Blue & Black Gift Hamper', 'Colourful Chocolate Gift Basket', 'Luxury Birthday Treat Box', 'Purple Birthday Surprise Hamper', 'Elegant White Gift Hamper']
 # Keep a name available for every photo so the template never receives Undefined.
 if len(featured_names) < len(photos):
  featured_names.extend([f'Gift Creation {i}' for i in range(len(featured_names)+1, len(photos)+1)])
 featured_names = featured_names[:len(photos)]
 return render_template('index.html', products=load_products(), photos=photos, featured_names=featured_names, ig=IG_URL)
@app.route('/admin', methods=['GET','POST'])
def admin():
 if request.method == 'POST' and 'login' in request.form:
  if request.form.get('password') == os.environ.get('ADMIN_PASSWORD','glamadmin123'):
   session['admin'] = True; return redirect(url_for('admin'))
  flash('Incorrect password.')
 if not session.get('admin'): return render_template('login.html')
 products=load_products()
 if request.method == 'POST' and 'save_product' in request.form:
  pid=request.form.get('id','').strip(); name=request.form.get('name','').strip(); price=request.form.get('price','').strip()
  if name and price:
   image=''
   f=request.files.get('image')
   if f and f.filename:
    filename=secure_filename(f.filename); f.save(IMG/filename); image=filename
   existing=next((x for x in products if str(x['id'])==pid),None) if pid else None
   if existing:
    existing.update(name=name,price=price,description=request.form.get('description',''),category=request.form.get('category','Gifts'))
    if image: existing['image']=image
   else:
    products.append({'id':max([x['id'] for x in products]+[0])+1,'name':name,'price':price,'description':request.form.get('description',''),'category':request.form.get('category','Gifts'),'image':image})
   save_products(products); flash('Product saved successfully.')
  return redirect(url_for('admin'))
 if request.method == 'POST' and 'delete_id' in request.form:
  products=[x for x in products if str(x['id'])!=request.form['delete_id']]; save_products(products); flash('Product deleted.'); return redirect(url_for('admin'))
 return render_template('admin.html', products=products)
@app.route('/logout')
def logout(): session.clear(); return redirect(url_for('home'))
if __name__ == '__main__': app.run(debug=True)
