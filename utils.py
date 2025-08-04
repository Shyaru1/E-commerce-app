import os
import secrets
from PIL import Image
from flask import current_app

def save_image(form_image):
    """Save uploaded image and return filename."""
    random_hex = secrets.token_hex(8)
    _, f_ext = os.path.splitext(form_image.filename)
    image_fn = random_hex + f_ext
    image_path = os.path.join(current_app.root_path, 'uploads', image_fn)
    
    # Create uploads directory if it doesn't exist
    os.makedirs(os.path.dirname(image_path), exist_ok=True)
    
    # Resize image to reduce file size
    output_size = (800, 800)
    img = Image.open(form_image)
    img.thumbnail(output_size)
    img.save(image_path)
    
    return image_fn

def format_currency(amount):
    """Format currency for display."""
    return f"${amount:.2f}"
