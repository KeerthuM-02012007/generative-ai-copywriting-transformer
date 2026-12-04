def create_prompt(product_name, description, platform, tone):
    prompt = f"""
Create marketing content for this product.

Product: {product_name}
Description: {description}
Platform: {platform}
Tone: {tone}

Generate a short, attractive marketing message.
Include a headline and call to action.
Add hashtags for Instagram only.
Avoid unsupported product claims.
"""

    return prompt
