# PriceTotal Streamlit App

A simple, user-friendly Streamlit application to extract item names and prices from images (e.g., receipts). The app simulates OCR extraction and provides a clean interface for managing a receipt-like list.

## Features
- Upload an image (JPG/PNG) and extract item name and price (stubbed for now)
- Edit or delete line items in a receipt list
- Running total of all items
- Clean, modern UI
- AWS AI model integration stubbed for future use

## Prerequisites
- Python 3.8+
- pip (Python package manager)


## Local Setup & Running Instructions

1. **Clone or download this repository**

2. **Navigate to the project directory**
   ```sh
   cd PriceTotal
   ```

3. **(Recommended) Create and activate a virtual environment**
   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

4. **Install dependencies**
   ```sh
   pip install -r requirements.txt
   ```

5. **Run the Streamlit app locally**
   ```sh
   streamlit run app.py
   ```

6. **Access the app in your browser**
   - By default, Streamlit runs on [http://localhost:8501](http://localhost:8501)
   - If the browser does not open automatically, copy and paste the link above into your browser.

### Troubleshooting & Tips
- If you see a warning about the port being in use, you can specify a different port:
  ```sh
  streamlit run app.py --server.port 8502
  ```
- If you make changes to the code, Streamlit will auto-reload the app. If not, click "Rerun" at the top right of the app.
- If you have issues with Python or package versions, ensure you are using Python 3.8 or newer and that your virtual environment is activated.
- To stop the app, press `Ctrl+C` in the terminal where Streamlit is running.

### Publishing/Deploying
- For public sharing, you can push this repo to GitHub and use [Streamlit Community Cloud](https://streamlit.io/cloud) or similar services to deploy.
- For local demos, running as above is sufficient.

## Notes
- The OCR/image-to-text feature is currently stubbed. Integration with AWS AI models can be added in the `extract_item_and_price_from_image` function in `app.py`.
- For best results, use clear images of receipts or price tags.

## License
MIT
