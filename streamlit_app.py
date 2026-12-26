import os
from pathlib import Path
import streamlit as st
from products import PRODUCTS, CATEGORIES, FLOWER_MEANINGS

st.set_page_config(page_title='Lily Bloom | Flower Boutique', page_icon='🌷', layout='wide', initial_sidebar_state='collapsed')
ROOT = Path(__file__).parent
IMAGE_BASE = 'https://raw.githubusercontent.com/duaa96880-collab/lily-bloom/main/'
CAT_NAMES = {c['slug']: c['name'] for c in CATEGORIES}
PAGES = ['Home', 'Bouquets', 'Meanings', 'Offers', 'About', 'Favourites', 'Cart']
PAGE_MAP = {'Shop Bouquets': 'Bouquets', 'Flower Meanings': 'Meanings', 'About & Contact': 'About', 'Shopping Cart': 'Cart'}

st.markdown('''<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
:root{--pink:#F6C9D5;--pink-dark:#B75D79;--cream:#FFF9F4;--beige:#E8D8C3;--green:#C8DCC8;--lilac:#DCCEF2;--ink:#49353D;}
.stApp{background:linear-gradient(180deg,#fffdfb 0%,#fff8f7 48%,#fffaf4 100%);color:var(--ink);font-family:'DM Sans',sans-serif}
.block-container{padding-top:1.15rem;padding-bottom:2.5rem;max-width:1440px}
[data-testid="stSidebar"]{display:none}
header[data-testid="stHeader"]{background:transparent}
h1,h2,h3,h4{font-family:'Playfair Display',Georgia,serif!important;color:#704453!important}
.lily-brand{display:flex;align-items:center;gap:13px;padding:8px 0 15px;border-bottom:1px solid #f0dfe2;margin-bottom:10px}
.lily-mark{display:flex;align-items:center;justify-content:center;width:48px;height:48px;border-radius:50%;background:linear-gradient(135deg,var(--pink),var(--lilac));font-size:25px}
.lily-name{font-family:'Playfair Display',Georgia,serif;font-size:2rem;font-weight:700;color:#704453;line-height:1.05}
.lily-tag{font-size:.78rem;color:#947781;letter-spacing:.11em;text-transform:uppercase;margin-top:4px}
/* Horizontal top navigation */
div[data-testid="stRadio"]{background:#fff;border:1px solid #f0dfe2;border-radius:18px;padding:7px 12px;margin:0 0 22px;box-shadow:0 5px 20px rgba(112,68,83,.05)}
div[data-testid="stRadio"]>label{display:none}
div[data-testid="stRadio"] div[role="radiogroup"]{display:flex;flex-direction:row;flex-wrap:wrap;gap:5px;justify-content:space-around}
div[data-testid="stRadio"] div[role="radiogroup"] label{border-radius:999px;padding:7px 15px;color:#795764;font-size:.92rem;transition:all .2s}
div[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked){background:#F6C9D5;color:#704453;font-weight:700}
div[data-testid="stRadio"] div[role="radiogroup"] label>div:first-child{display:none}
.hero{padding:clamp(1.4rem,4vw,3.3rem);border-radius:28px;background:linear-gradient(115deg,#FCE8ED 0%,#FFF9F4 54%,#E8F0E6 100%);border:1px solid #f0dce0;margin-bottom:1.25rem;box-shadow:0 12px 34px rgba(112,68,83,.06)}
.eyebrow{color:#B75D79;letter-spacing:.16em;text-transform:uppercase;font-size:.76rem;font-weight:700}
.hero-title{font-family:'Playfair Display',Georgia,serif;font-size:clamp(2.35rem,5vw,4.4rem);line-height:1.06;color:#704453;margin:.55rem 0 1rem}
.hero-copy{font-size:1.04rem;color:#795f68;max-width:680px;line-height:1.75}
.price{color:#A64F6C;font-weight:700;font-size:1.12rem}
div.stButton>button{border-radius:999px;border:1px solid #E6B7C5;color:#8B4D63;background:#fffdfc;min-height:2.55rem;transition:all .18s}
div.stButton>button:hover{border-color:#B75D79;background:#FCE8ED;color:#704453}
.stTextInput input,.stSelectbox div[data-baseweb="select"]>div{border-radius:14px;border-color:#EBD9DD;background:#fffdfc}
[data-testid="stMetric"]{background:#fff;border:1px solid #f0dfe2;padding:15px;border-radius:18px}
div[data-testid="stVerticalBlockBorderWrapper"]{background:rgba(255,255,255,.86);border-color:#F0DFE2!important;border-radius:20px;box-shadow:0 6px 22px rgba(112,68,83,.045)}
.stAlert{border-radius:15px}
footer{visibility:hidden}
@media(max-width:700px){.lily-name{font-size:1.6rem}div[data-testid="stRadio"] div[role="radiogroup"]{justify-content:flex-start}div[data-testid="stRadio"] div[role="radiogroup"] label{padding:6px 10px;font-size:.82rem}}
</style>''', unsafe_allow_html=True)

if 'page' not in st.session_state:
    st.session_state.page = 'Home'
if 'top_nav' not in st.session_state:
    st.session_state.top_nav = PAGE_MAP.get(st.session_state.page, st.session_state.page)
if 'favorites' not in st.session_state:
    st.session_state.favorites = set()
if 'cart' not in st.session_state:
    st.session_state.cart = {}

# Header and top horizontal navigation
st.markdown('''<div class="lily-brand"><div class="lily-mark">🌷</div><div><div class="lily-name">Lily Bloom</div><div class="lily-tag">Flowers for every little feeling</div></div></div>''', unsafe_allow_html=True)
nav_labels = {'Home':'Home', 'Bouquets':'Bouquets', 'Meanings':'Flower Meanings', 'Offers':'Offers', 'About':'About Us', 'Favourites':'♡ Favourites', 'Cart':'🛍 Cart'}
current = st.session_state.top_nav if st.session_state.top_nav in PAGES else 'Home'
st.radio('Main navigation', PAGES, format_func=lambda x: nav_labels[x], horizontal=True, label_visibility='collapsed', key='top_nav')
page = st.session_state.top_nav
st.session_state.page = page


def money(n):
    return f'{n:,} IQD'


def img(p):
    local = ROOT / 'images' / p['image']
    if local.exists():
        return str(local)
    return IMAGE_BASE + p['image']


def go(page_name, category=None):
    st.session_state.top_nav = page_name
    st.session_state.page = page_name
    if category:
        st.session_state.shop_category = category
    st.rerun()


def add_cart(pid):
    st.session_state.cart[pid] = st.session_state.cart.get(pid, 0) + 1


def product_card(p, prefix):
    with st.container(border=True):
        st.image(img(p), use_container_width=True)
        st.markdown(f'#### {p["name"]}')
        st.caption(f'{p["color"].title()} · {CAT_NAMES.get(p["category"], "Bouquet")}')
        st.write(p['description'])
        st.markdown(f'<div class="price">{money(p["price"])}</div>', unsafe_allow_html=True)
        a, b = st.columns(2)
        saved = p['id'] in st.session_state.favorites
        if a.button('♥ Saved' if saved else '♡ Favourite', key=f'{prefix}_fav_{p["id"]}', use_container_width=True):
            if saved:
                st.session_state.favorites.remove(p['id'])
            else:
                st.session_state.favorites.add(p['id'])
            st.rerun()
        if b.button('Add to cart', key=f'{prefix}_cart_{p["id"]}', use_container_width=True):
            add_cart(p['id'])
            st.toast(f'{p["name"]} added to your demo cart.')
            st.rerun()


def grid(items, prefix, cols=3):
    if not items:
        st.info('No bouquets match. Try a different search or category.')
        return
    for start in range(0, len(items), cols):
        row = st.columns(cols, gap='medium')
        for col, p in zip(row, items[start:start + cols]):
            with col:
                product_card(p, prefix)


if page == 'Home':
    st.markdown('''<div class="hero"><div class="eyebrow">A little beauty, thoughtfully gathered</div><div class="hero-title">Let your feelings<br>find their flowers.</div><div class="hero-copy">Thoughtfully arranged bouquets for celebrations, quiet thank-yous, and the people who make life bloom.</div></div>''', unsafe_allow_html=True)
    cta, spacer = st.columns([1, 3])
    with cta:
        if st.button('Explore bouquets  →', use_container_width=True):
            go('Bouquets')
    m1, m2, m3 = st.columns(3)
    m1.metric('Bouquet designs', len(PRODUCTS))
    m2.metric('Collections', len(CATEGORIES))
    m3.metric('Made for', 'Every moment')
    st.markdown('### Explore our collections')
    for start in range(0, len(CATEGORIES), 3):
        cols = st.columns(3)
        for col, c in zip(cols, CATEGORIES[start:start + 3]):
            with col, st.container(border=True):
                st.subheader(c['name'])
                st.write(c['description'])
                if st.button('Explore collection →', key=f'home_{c["slug"]}', use_container_width=True):
                    go('Bouquets', c['slug'])
    st.markdown('### Featured bouquets')
    grid([p for p in PRODUCTS if p['featured']], 'featured')
    st.markdown('''<div class="hero" style="padding:1.4rem;background:linear-gradient(110deg,#F2EAFB,#FFF9F4,#FCE8ED)"><div class="eyebrow">A thoughtful little gift</div><h3>Make an ordinary day feel special.</h3><div class="hero-copy">Find the flowers that say what words sometimes cannot.</div></div>''', unsafe_allow_html=True)
    st.caption('Prototype store · Prices in Iraqi dinars · Checkout is not connected yet.')

elif page == 'Bouquets':
    st.markdown('<div class="eyebrow">The collection</div>', unsafe_allow_html=True)
    st.title('Find your bouquet')
    st.write('Search by name, colour, or description, then filter by collection.')
    x, y = st.columns([2, 1])
    with x:
        query = st.text_input('Search bouquets', placeholder='Try pink, roses, celebration…')
    with y:
        options = ['all'] + [c['slug'] for c in CATEGORIES]
        labels = {'all': 'All collections', **CAT_NAMES}
        default = st.session_state.pop('shop_category', 'all')
        default = default if default in options else 'all'
        category = st.selectbox('Collection', options, index=options.index(default), format_func=lambda v: labels[v])
    sort = st.selectbox('Sort by', ['Featured first', 'Price: low to high', 'Price: high to low', 'Name A–Z'])
    results = [p for p in PRODUCTS if category == 'all' or p['category'] == category]
    if query.strip():
        q = query.casefold().strip()
        results = [p for p in results if q in p['name'].casefold() or q in p['description'].casefold() or q in p['color'].casefold()]
    if sort == 'Featured first':
        results.sort(key=lambda p: (not p['featured'], p['name']))
    elif sort == 'Price: low to high':
        results.sort(key=lambda p: p['price'])
    elif sort == 'Price: high to low':
        results.sort(key=lambda p: p['price'], reverse=True)
    else:
        results.sort(key=lambda p: p['name'].casefold())
    st.caption(f'{len(results)} bouquet design(s)')
    grid(results, 'shop')

elif page == 'Meanings':
    st.markdown('<div class="eyebrow">The language of flowers</div>', unsafe_allow_html=True)
    st.title('Flower meanings')
    st.write('Flowers can say a little more when you know the meaning behind them.')
    for start in range(0, len(FLOWER_MEANINGS), 2):
        cols = st.columns(2)
        for col, item in zip(cols, FLOWER_MEANINGS[start:start + 2]):
            with col, st.container(border=True):
                st.subheader(item[0])
                st.write(item[1])
                st.caption(item[2])

elif page == 'Offers':
    st.markdown('<div class="eyebrow">Little treats, lovely moments</div>', unsafe_allow_html=True)
    st.title('Featured & special picks')
    st.write('Discover selected bouquets for thoughtful gifts and special occasions.')
    grid([p for p in PRODUCTS if p['featured']], 'offers')

elif page == 'About':
    st.markdown('<div class="eyebrow">Our little story</div>', unsafe_allow_html=True)
    st.title('About Lily Bloom')
    st.markdown('<div class="hero"><div class="hero-title" style="font-size:2.5rem">Every bouquet has a story.</div><div class="hero-copy">Lily Bloom is a flower boutique concept built around thoughtful gestures and beautiful everyday moments.</div></div>', unsafe_allow_html=True)
    st.subheader('Contact and ordering')
    st.write('This version is a prototype. It does not process payments or send orders to a florist yet.')
    number = os.getenv('LILY_BLOOM_WHATSAPP', '').strip()
    if number:
        st.link_button('Contact via WhatsApp', f'https://wa.me/{number}')
    else:
        st.info('WhatsApp contact is not configured. Add a business number only when you are ready to make it public.')

elif page == 'Favourites':
    st.markdown('<div class="eyebrow">Your saved designs</div>', unsafe_allow_html=True)
    st.title('Favourites')
    grid([p for p in PRODUCTS if p['id'] in st.session_state.favorites], 'favs')
    if st.session_state.favorites and st.button('Clear all favourites'):
        st.session_state.favorites.clear()
        st.rerun()

elif page == 'Cart':
    st.markdown('<div class="eyebrow">Your selection</div>', unsafe_allow_html=True)
    st.title('Shopping cart')
    st.caption('Demo cart only — no order or payment is submitted.')
    items = [p for p in PRODUCTS if p['id'] in st.session_state.cart]
    if not items:
        st.info('Your cart is empty. Visit Bouquets to add a design.')
    else:
        total = 0
        for p in items:
            qty = st.session_state.cart[p['id']]
            cols = st.columns([3, 1, 1, 1])
            cols[0].markdown(f'**{p["name"]}**  \n{money(p["price"])} each')
            cols[1].write(f'Qty: {qty}')
            cols[2].write(money(p['price'] * qty))
            if cols[3].button('Remove', key=f'remove_{p["id"]}'):
                del st.session_state.cart[p['id']]
                st.rerun()
            total += p['price'] * qty
        st.divider()
        st.subheader(f'Total: {money(total)}')
        st.warning('Checkout is not connected yet.')
        if st.button('Clear cart'):
            st.session_state.cart.clear()
            st.rerun()

st.divider()
st.caption('Lily Bloom · Flower boutique prototype · Built with Streamlit')
