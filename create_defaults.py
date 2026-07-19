import os
from PIL import Image, ImageDraw

def create_default_images():
    base_dir = r"c:\Users\KANAK\Documents\GitHub\SocialSphere\SocialSphere-main"
    defaults_dir = os.path.join(base_dir, "media", "defaults")
    os.makedirs(defaults_dir, exist_ok=True)

    # Create default avatar
    avatar_path = os.path.join(defaults_dir, "default-avatar.png")
    if not os.path.exists(avatar_path):
        img = Image.new('RGB', (200, 200), color = (200, 200, 200))
        d = ImageDraw.Draw(img)
        # Draw a simple person silhouette or just leave it blank grey
        # For simplicity, we just leave it grey with a border or something, or even just solid color.
        # Let's draw a white circle inside
        d.ellipse([40, 40, 160, 160], fill=(255, 255, 255))
        img.save(avatar_path)
        print(f"Created {avatar_path}")

    # Create default banner
    banner_path = os.path.join(defaults_dir, "default-banner.png")
    if not os.path.exists(banner_path):
        img = Image.new('RGB', (800, 200), color = (150, 150, 150))
        img.save(banner_path)
        print(f"Created {banner_path}")

if __name__ == "__main__":
    create_default_images()
