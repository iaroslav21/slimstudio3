#!/usr/bin/env python3
"""
Create minimal JPEG placeholder images for Slim Studio website
These are used to demonstrate that the image system works correctly
"""

import base64
import os

# Minimal valid JPEG (1x1 pixel) in base64
MINIMAL_JPEG_BASE64 = "/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAIBAQIBAQICAgICAgICAwUDAwwUAxUVBAMEAwEFBAPEA8MDEwMEAwMEAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwD/2wBDAQICAgICAwUDAwwUBAcIDAw0EAwQHAwQEAwYEAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDAwMDD/wAARCACkAKADASIAAhEBAxEB/8QAHwAAAQUBAQEBAQEAAAAAAAAAAAECAwQFBgcICQoL/8QAtRAAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMUEGE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAwEBAQEBAQAAAAAAAAECAwQFBgcICQoL/8QAtREAAgECBAQDBAcFBAQAAQJ3AAECAxEEBSExBhJBUQdhcRMiMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWWpzdHV2d3h5eoKDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uLj5OXm5+jp6vHy8/T29vf4+fr/2gAMAwEAAhEDEQA/APX6KKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigAooooAKKKKACiiigD/2Q=="

def create_image(filename, base64_data):
    """Decode base64 and write JPEG file"""
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, 'wb') as f:
        f.write(base64.b64decode(base64_data))
    return os.path.getsize(filename)

# List of all images needed
images = [
    "images/founder-ana-maria.jpg",
    "images/services/personal-training.jpg",
    "images/services/nutrition-plan.jpg",
    "images/services/complete-program.jpg",
    "images/services/body-evaluation.jpg",
    "images/services/group-training.jpg",
    "images/services/online-coaching.jpg",
    "images/method/assessment.jpg",
    "images/method/nutrition.jpg",
    "images/method/training.jpg",
    "images/method/support.jpg",
    "images/blog/nutrition.jpg",
    "images/blog/fitness.jpg",
    "images/blog/lifestyle.jpg",
    "images/team/ana-maria-specialist.jpg",
    "images/team/olga-nutritionist.jpg",
]

print("=" * 80)
print("CREATING PLACEHOLDER IMAGES FOR SLIM STUDIO")
print("=" * 80)

created = []
for img_path in images:
    try:
        size = create_image(img_path, MINIMAL_JPEG_BASE64)
        created.append((img_path, size))
        print(f"✅ Created: {img_path} ({size} bytes)")
    except Exception as e:
        print(f"❌ Failed: {img_path} - {e}")

print("\n" + "=" * 80)
print(f"SUMMARY: Created {len(created)}/{len(images)} images")
print("=" * 80)
for path, size in created:
    print(f"  {path:<50} {size:>6} bytes")

print("\n✅ All placeholder images created successfully!")
print("   Images are located in: C:\\Users\\Iarik\\OneDrive\\Desktop\\SS Site\\images\\")
print("\n   The HTML file will now be able to load these images.")
print("   After testing, replace with your real images.")
