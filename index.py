
import os
from flask import Flask, redirect, render_template, request, session, url_for
import pandas as pd

base_dir = os.path.dirname(os.path.abspath(__file__))
template_dir = os.path.join(base_dir, 'templates')

app = Flask(__name__, template_folder=template_dir)


# STEP 1: YOUR PRODUCT DATA
products = pd.DataFrame([
    ['LIP1', 'Red Lipstick', 24.99, 'lipstick', 'https://ak.picdn.net/shutterstock/videos/1106495333/thumb/1.jpg'],
    ['LIP2', 'Pink Lipstick', 24.99, 'lipstick', 'https://static.vecteezy.com/system/resources/previews/026/446/348/non_2x/shiny-pink-lipstick-adds-elegance-to-women-glamourous-fashion-collection-generated-by-ai-free-photo.jpg'],
    ['FND1', 'Light Foundation', 39.99, 'foundation', 'https://png.pngtree.com/png-clipart/20230425/original/pngtree-liquid-foundation-makeup-beauty-splash-png-image_9099958.png'],
    ['FND2', 'Dark Foundation', 39.99, 'foundation', 'https://img.freepik.com/premium-photo/elegant-still-life-composition-featuring-corrective-creams_535844-9662.jpg'],
    ['MAS1', 'Black Mascara', 19.99, 'mascara', 'https://coloru.com/wp-content/uploads/2023/06/YN_LUX_MASC_BLK.jpeg'],
    ['MAS2', 'Brown Mascara', 19.99, 'mascara', 'https://cdn.shopify.com/s/files/1/0011/0926/2454/products/444005BurgundyMiniMascaraSwatch_1024x.jpg?v=1662754250'],
    ['EYE1', 'Black Eyeliner', 14.99, 'eyeliner', 'https://i.pinimg.com/originals/19/7f/94/197f944d3349174642758ade1f03c8c9.jpg'],
    ['EYE2', 'Eyeshadow Palette', 44.99, 'eyeshadow', 'https://www.gosupps.com/media/catalog/product/cache/25/image/1500x/040ec09b1e35df139433887a97daa66f/7/1/71c9oAMDChS._SL1500_.jpg'],
    ['BLU1', 'Peach Blush', 22.99, 'blush', 'https://seraphinebotanicals.com/cdn/shop/products/lychee.jpg?v=1717054185'],
    ['BLU2', 'Pink Blush', 22.99, 'blush', 'https://thebeautylookbook.com/wp-content/uploads/2023/06/Makeup-By-Mario-Soft-Pop-Plumping-Cream-Blush-Veil-PinchMePink-1365x2048.jpg'],
    ['CON1', 'Concealer', 18.99, 'concealer', 'https://assets.myntassets.com/h_200,w_200,c_fill,g_auto/h_1440,q_100,w_1080/v1/assets/images/21462230/2024/2/23/380de538-0249-4c0b-a454-f21a280bc8501708672885896-FACES-CANADA-High-Cover-Concealer-with-Shea-Butter--Vitamin--1.jpg'],
    ['N1', 'Pink Nail Polish', 12.99, 'nail_polish', 'https://www.memecosmetics.fr/5555-home_default/manicure-kit-peony.jpg'],
    ['N2', 'Red Nail Polish', 12.99, 'nail_polish', 'https://m.media-amazon.com/images/I/61j3jTn8KlL.jpg'],
    ['ACC1', 'Makeup Brush Set', 29.99, 'accessory', 'https://img.kwcdn.com/product/fancy/1334c3ba-b592-4ff1-b41f-b5d8fa8dbdb4.jpg?imageMogr2/auto-orient%7CimageView2/2/w/800/q/70/format/webp'],
    ['REM1', 'Makeup Remover', 15.99, 'remover', 'https://images.squarespace-cdn.com/content/v1/5d5da0510df7c800018798fc/1575652100096-XX47VI4AWLE0XJ4IOR53/YN_DL_ACT_MKP_RMVR_WSWP_97641_V2_WEB_2500px.jpg'],
    ['LIN1', 'Brown Lip Liner', 9.99, 'lip_liner', 'https://assets.myntassets.com/w_360,q_50,,dpr_2,fl_progressive,f_webp/assets/images/2025/MARCH/17/CWAWW4PS_97400391c0804dfcbae050b738e8f474.jpg'],
    ['LIN2', 'Red Lip Liner', 9.99, 'lip_liner', 'https://www.milanicosmetics.com/cdn/shop/files/1_ColorStatement_Lipliner_02_PDP_PoductWithSwatch_2000x.png?v=1688166670'],
    ['NREM1', 'Nail Polish Remover', 10.99, 'nail_remover', 'https://img-1.kwcdn.com/product/fancy/6be60a1a-07bb-4268-8893-a60dd5a18ae4.jpg?imageView2/2/w/800/q/70/format/webp']
], columns=['id', 'name', 'price', 'category', 'image'])

purchases = pd.DataFrame([
    # Original Users
    ['U1', 'LIP1'], ['U1', 'FND1'], ['U1', 'MAS1'], ['U1', 'ACC1'],
    ['U2', 'LIP2'], ['U2', 'FND2'], ['U2', 'MAS2'], ['U2', 'N1'],
    ['U3', 'MAS1'], ['U3', 'EYE1'], ['U3', 'EYE2'], ['U3', 'REM1'],
    ['U4', 'FND1'], ['U4', 'CON1'], ['U4', 'LIP1'], ['U4', 'LIN1'],
    ['U5', 'EYE2'], ['U5', 'BLU1'], ['U5', 'BLU2'], ['U5', 'ACC1'],
    ['U6', 'LIP1'], ['U6', 'BLU2'], ['U6', 'EYE1'], ['U6', 'N2'],
    
    # New Users to link the new products
    ['U7', 'N1'], ['U7', 'NREM1'], ['U7', 'ACC1'], # Nail care user
    ['U8', 'LIN1'], ['U8', 'LIP1'], ['U8', 'REM1'], # Lip kit user
    ['U9', 'ACC1'], ['U9', 'FND1'], ['U9', 'BLU1'], # Tools & Face user
    ['U10', 'N2'], ['U10', 'NREM1'], ['U10', 'EYE2'] # Bold look user
], columns=['user', 'product'])

# 3. ROUTES
@app.route('/')
def home():
    items = products.to_dict(orient='records')
    cart_count = len(session.get('cart', []))
    return render_template('index.html', items=items, cart_count=cart_count)

@app.route('/add/<pid>')
def add_to_cart(pid):
    # 1. ADD TO CART LOGIC
    cart = session.get('cart', [])
    cart.append(pid)
    session['cart'] = cart

    # 2. RECOMMENDATION LOGIC (Pop up logic)
    # Find users who bought this product
    users_who_bought = purchases[purchases['product'] == pid]['user'].unique()
    
    # Find what else those users bought
    other_products = purchases[purchases['user'].isin(users_who_bought) & (purchases['product'] != pid)]
    
    # Get top 3 recommendations
    rec_ids = other_products['product'].value_counts().head(3).index.tolist()
    
    if not rec_ids:
        recs = products[products['id'] != pid].head(3).to_dict(orient='records')
    else:
        recs = products[products['id'].isin(rec_ids)].to_dict(orient='records')

    # 3. RENDER THE PAGE WITH RECS VISIBLE
    items = products.to_dict(orient='records')
    selected_name = products[products['id'] == pid]['name'].values[0]
    cart_count = len(session['cart'])
    
    # We return index.html but include the recommendations variable
    return render_template('index.html', 
                           items=items, 
                           recommendations=recs, 
                           selected_name=selected_name, 
                           cart_count=len(session['cart']),
                           show_modal=True) # This triggers the pop-up

# --- NEW: REMOVE FROM CART ---
@app.route('/remove/<pid>')
def remove_from_cart(pid):
    cart = session.get('cart', [])
    if pid in cart:
        cart.remove(pid) # Removes only one instance of the product
    session['cart'] = cart
    return redirect(url_for('show_cart'))

@app.route('/recommend/<pid>')
def recommend(pid):
    users_who_bought = purchases[purchases['product'] == pid]['user'].unique()
    other_products = purchases[purchases['user'].isin(users_who_bought) & (purchases['product'] != pid)]
    rec_ids = other_products['product'].value_counts().head(3).index.tolist()
    
    if not rec_ids:
        recs = products[products['id'] != pid].head(3).to_dict(orient='records')
    else:
        recs = products[products['id'].isin(rec_ids)].to_dict(orient='records')

    items = products.to_dict(orient='records')
    selected_name = products[products['id'] == pid]['name'].values[0]
    cart_count = len(session.get('cart', []))
    return render_template('index.html', items=items, recommendations=recs, selected_name=selected_name, cart_count=cart_count)

@app.route('/cart')
def show_cart():
    cart_ids = session.get('cart', [])
    counts = {}
    for pid in cart_ids:
        counts[pid] = counts.get(pid, 0) + 1
    
    cart_items = []
    total = 0
    for pid, qty in counts.items():
        try:
            p_info = products[products['id'] == pid].iloc[0]
            item_total = p_info['price'] * qty
            total += item_total
            cart_items.append({
                'id': pid, # Added ID for the remove link
                'name': p_info['name'], 
                'price': p_info['price'], 
                'quantity': qty, 
                'item_total': item_total
            })
        except IndexError:
            continue
            
    return render_template('cart.html', items=cart_items, total=total)

# --- UPDATED: CHECKOUT HANDLES POST DATA ---
@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        # Capture the new phone field along with others
        user_info = {
            'name': request.form.get('name'),
            'phone': request.form.get('phone'),      # <--- Added this
            'address': request.form.get('address'),
            'payment': request.form.get('payment_method')
        }
        
        # Logic to "process" the order
        session['cart'] = []
        return render_template('checkout.html', user=user_info, success=True)
    
    return render_template('checkout.html', success=False)

if __name__ == "__main__":
    app.run(debug=True)