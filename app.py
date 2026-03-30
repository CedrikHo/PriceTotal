import streamlit as st
import datetime
from PIL import Image
from typing import List, Dict

st.set_page_config(page_title="PriceTotal - Receipt Extractor", layout="centered")
st.title("🧾 PriceTotal: Receipt Item Extractor")

st.markdown("""
Upload an image of a receipt or item. We'll extract the item name and price for you. 

*Simple, clean, and user-friendly.*
""")

# Internal stats for shopping experience
def get_stats():
    if 'shopping_stats' not in st.session_state:
        st.session_state['shopping_stats'] = {
            'start_time': None,
            'end_time': None
        }
    return st.session_state['shopping_stats']

# Placeholder for receipt items
def get_receipt_items() -> List[Dict]:
    if 'receipt_items' not in st.session_state:
        st.session_state['receipt_items'] = []
    return st.session_state['receipt_items']

def get_stats():
    if 'shopping_stats' not in st.session_state:
        st.session_state['shopping_stats'] = {
            'start_time': None,
            'end_time': None
        }
    return st.session_state['shopping_stats']


# Placeholder for AWS OCR stub
def extract_item_and_price_from_image(image: Image.Image) -> Dict:
    # TODO: Replace with AWS AI model integration
    # For now, return a stubbed result simulating OCR output
    # Simulate extracting text from image
    import random
    demo_texts = [
        "Apple 1.99",
        "Banana 0.99",
        "Orange Juice 3.49",
        "Undetermined"
    ]
    raw_text = random.choice(demo_texts)
    # Simple parsing: last word is price if it's a float, rest is name
    parts = raw_text.rsplit(' ', 1)
    if len(parts) == 2 and parts[1].replace('.', '', 1).isdigit():
        name, price = parts[0], float(parts[1])
    else:
        name, price = "Undetermined", None
    return {"name": name, "price": price, "raw_text": raw_text}

# Image upload
# --- File uploader with counter key ---
if 'upload_counter' not in st.session_state:
    st.session_state['upload_counter'] = 0
uploader_key = f"uploader_{st.session_state['upload_counter']}"
uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"], key=uploader_key)
if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", width=600)
    # Auto-extract on upload
    result = extract_item_and_price_from_image(image)
    name_missing = not result["name"] or result["name"] == "Undetermined"
    price_missing = result["price"] is None
    if name_missing or price_missing:
        st.warning("Some information is missing. Please fill in the details below and confirm.")
        name = st.text_input("Item Name", value="" if name_missing else result["name"], key="manual_name")
        price = st.number_input("Price", min_value=0.0, step=0.01, value=0.0 if price_missing else float(result["price"]), key="manual_price")
        if st.button("Confirm and Add to Receipt"):
            if name.strip() and price > 0:
                new_item = {"name": name.strip(), "price": float(price), "raw_text": result["raw_text"]}
                get_receipt_items().append(new_item)
                stats = get_stats()
                if stats['start_time'] is None:
                    stats['start_time'] = datetime.datetime.now()
                st.success(f"Added: {new_item['name']} (${new_item['price']:.2f})")
                st.session_state['upload_counter'] += 1  # Increment to reset uploader
                st.rerun()
            else:
                st.error("Both item name and price are required.")
    else:
        new_item = {
            "name": result["name"],
            "price": result["price"],
            "raw_text": result["raw_text"]
        }
        get_receipt_items().append(new_item)
        stats = get_stats()
        if stats['start_time'] is None:
            stats['start_time'] = datetime.datetime.now()
        st.success(f"Added: {new_item['name']} (${new_item['price']:.2f})")
        st.session_state['upload_counter'] += 1  # Increment to reset uploader
        st.rerun()

# Show receipt list (UI to be built in next steps)

# --- Show receipt list at the top ---
st.header("Receipt Items")
items = get_receipt_items()
if not items:
    st.info("No items added yet. Upload an image to get started.")
else:
    import pandas as pd
    df = pd.DataFrame(items)
    if not df.empty:
        total = sum(item["price"] for item in items if item["price"] is not None)
        for idx, item in enumerate(items):
            cols = st.columns([4, 2, 1, 1])
            if st.session_state.get(f"edit_{idx}", False):
                new_name = cols[0].text_input("Item Name", value=item["name"], key=f"name_{idx}")
                new_price = cols[1].number_input("Price", value=item["price"] if item["price"] is not None else 0.0, min_value=0.0, step=0.01, key=f"price_{idx}")
                if cols[2].button("💾", key=f"save_{idx}", help="Save"):
                    items[idx]["name"] = new_name
                    items[idx]["price"] = float(new_price)
                    st.session_state[f"edit_{idx}"] = False
                if cols[3].button("❌", key=f"cancel_{idx}", help="Cancel"):
                    st.session_state[f"edit_{idx}"] = False
            else:
                cols[0].markdown(f"**{item['name']}**")
                cols[1].markdown(f"${item['price']:.2f}" if item["price"] is not None else "-")
                if cols[2].button("✏️", key=f"edit_{idx}", help="Edit"):
                    st.session_state[f"edit_{idx}"] = True
                if cols[3].button("🗑️", key=f"delete_{idx}", help="Delete"):
                    items.pop(idx)
                    st.rerun()
        st.markdown(f"**Total: ${total:.2f}**")
    else:
        st.info("No valid items to display.")


# --- Shopping Experience Stats ---
show_stats = st.toggle("Shopping Experience", value=False)
stats = get_stats()
if show_stats:
    st.subheader("🛒 Shopping Experience Stats")
    if stats['start_time']:
        st.write(f"Start Time: {stats['start_time'].strftime('%Y-%m-%d %H:%M:%S')}")
    else:
        st.write("Start Time: Not started")
    if stats['end_time']:
        st.write(f"End Time: {stats['end_time'].strftime('%Y-%m-%d %H:%M:%S')}")
        duration = stats['end_time'] - stats['start_time'] if stats['start_time'] else None
        if duration:
            st.write(f"Duration: {str(duration).split('.')[0]}")
    else:
        st.write("End Time: In progress")
    st.write(f"Total Items: {len(get_receipt_items())}")
    total = sum(item["price"] for item in get_receipt_items() if item["price"] is not None)
    st.write(f"Running Total: ${total:.2f}")

# --- End Shopping Experience Button ---

# --- Calculate Total and Show Receipt ---

# --- Always show pretty receipt table ---
if items:
    import pandas as pd
    df = pd.DataFrame(items)
    df_display = df[["name", "price"]].copy()
    df_display["price"] = df_display["price"].apply(lambda x: f"${x:.2f}" if x is not None else "-")
    st.table(df_display.rename(columns={"name": "Item", "price": "Price"}))
    total = sum(item["price"] for item in items if item["price"] is not None)
    st.markdown(f"**Total: ${total:.2f}**")

# Footer
st.markdown("---")
st.caption("© 2026 PriceTotal. AWS AI integration coming soon.")
