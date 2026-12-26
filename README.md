# Lily Bloom — Streamlit Flower Boutique

A pastel floral boutique prototype built with Python and Streamlit. The interface uses Lily Bloom's soft pink, white, beige, light green, and lilac palette, with horizontal navigation at the top.

## Features

- Top horizontal navigation
- Home page with featured bouquets and collection links
- Bouquet catalogue with search, category filters, and sorting
- Product cards with favourite and demo-cart actions
- Favourites page
- Demo shopping cart with quantity totals and removal
- Flower meanings, offers, and About/Contact pages
- Prices displayed in Iraqi dinars (IQD)

## Requirements

- Python 3.10 or newer recommended
- Internet access is recommended for bouquet images if local image files are not included

## Run on Windows (VS Code terminal)

Open this folder in VS Code, then run these commands one at a time:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run streamlit_app.py
```

Open the local URL shown in the terminal, usually `http://localhost:8501`.

If you see a PowerShell script-execution error, these commands intentionally use the virtual environment's Python directly, so activation is not required.

## Bouquet images

The app looks for `bouquet-01.jpg` through `bouquet-31.jpg` inside the `images/` folder first. If a local image is missing, it tries the corresponding image from the Lily Bloom GitHub repository. For best reliability, add the image files to `images/`. See `images/README.txt`.

## Deploy to Streamlit Community Cloud

1. Upload/push this project's files to a GitHub repository you control.
2. Open Streamlit Community Cloud and create a new app.
3. Select the repository and branch.
4. Set the main file path to `streamlit_app.py`.
5. Deploy and test the public URL.

## Important notes

- Favourites and cart are prototype features stored in the current Streamlit session; they are not a permanent customer database.
- Checkout and payment processing are not connected.
- To show a public WhatsApp contact button, configure an environment variable named `LILY_BLOOM_WHATSAPP` with the international number digits only. Do not commit private credentials or secrets.
