import os
import sys
from PIL import Image
from scipy.ndimage import binary_fill_holes
import numpy as np

def generate_icons():
    root = os.path.abspath(r'C:/Github/coffee_tracker')
    src_path = r'C:/Users/Amir Hossein/.gemini/antigravity/brain/c34dcfe5-190c-432f-bb8b-982eb684cbe6/.user_uploaded/media_1794245030403_1545cc1b.png'

    print(f'Loading source logo from: {src_path}')
    im_src = Image.open(src_path)
    arr = np.array(im_src)
    alphas = arr[:, :, 3]

    # 1. Fill holes in calendar to identify inner coffee cup and dot cutouts
    solid_mask = alphas > 100
    filled_mask = binary_fill_holes(solid_mask)

    # Base layer where filled mask is solid white
    base_white_holes = np.zeros((1024, 1024, 4), dtype=np.uint8)
    base_white_holes[filled_mask] = [255, 255, 255, 255]

    # Composite original image over white holes:
    # Outer area remains transparent, inner holes become solid pure white with antialiased edges
    im_base = Image.fromarray(base_white_holes, mode='RGBA')
    im_clean_mark = Image.alpha_composite(im_base, im_src)

    # Crop to exact bounding box of the logo mark
    clean_arr = np.array(im_clean_mark)
    clean_alphas = clean_arr[:, :, 3]
    ymin, xmin = np.argwhere(clean_alphas > 10).min(axis=0)
    ymax, xmax = np.argwhere(clean_alphas > 10).max(axis=0)

    cropped_mark = im_clean_mark.crop((xmin, ymin, xmax + 1, ymax + 1))
    cw, ch = cropped_mark.size
    print(f'Cropped mark dimensions: {cw} x {ch}')

    # 2. Master App Icon (1024x1024, white background, matching Image 2 reference)
    target_h = 693
    target_w = int(round(cw * (target_h / ch))) # 640
    mark_master = cropped_mark.resize((target_w, target_h), Image.Resampling.LANCZOS)

    master_icon = Image.new('RGBA', (1024, 1024), (255, 255, 255, 255))
    offset_x = (1024 - target_w) // 2
    offset_y = (1024 - target_h) // 2
    master_icon.alpha_composite(mark_master, (offset_x, offset_y))

    # Master Transparent Logo (1024x1024, transparent background)
    master_logo_transparent = Image.new('RGBA', (1024, 1024), (0, 0, 0, 0))
    master_logo_transparent.alpha_composite(mark_master, (offset_x, offset_y))

    # Save master assets
    master_icon_path = os.path.join(root, 'assets', 'icons', 'app_icon.png')
    master_logo_path = os.path.join(root, 'assets', 'icons', 'app_logo.png')
    os.makedirs(os.path.dirname(master_icon_path), exist_ok=True)
    master_icon.save(master_icon_path, format='PNG')
    master_logo_transparent.save(master_logo_path, format='PNG')
    print(f'Saved master icon: {master_icon_path}')
    print(f'Saved master logo: {master_logo_path}')

    # 3. Android Adaptive Foregrounds
    # Android adaptive safe zone is 66dp in 108dp (diameter 61.1%).
    # In 432x432 (xxxhdpi): canvas=432, mark height=210, width=194 (max distance = 125.7 px < 132 px safe radius)
    android_fg_sizes = {
        'mipmap-mdpi': 108,
        'mipmap-hdpi': 162,
        'mipmap-xhdpi': 216,
        'mipmap-xxhdpi': 324,
        'mipmap-xxxhdpi': 432,
    }

    for folder, canvas_size in android_fg_sizes.items():
        fg_canvas = Image.new('RGBA', (canvas_size, canvas_size), (0, 0, 0, 0))
        # Scale mark proportionally: 210/432 of canvas height
        fg_h = int(round(canvas_size * (210.0 / 432.0)))
        fg_w = int(round(cw * (fg_h / ch)))
        fg_mark = cropped_mark.resize((fg_w, fg_h), Image.Resampling.LANCZOS)
        ox = (canvas_size - fg_w) // 2
        oy = (canvas_size - fg_h) // 2
        fg_canvas.alpha_composite(fg_mark, (ox, oy))
        
        target_path = os.path.join(root, 'android', 'app', 'src', 'main', 'res', folder, 'ic_launcher_foreground.png')
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        fg_canvas.save(target_path, format='PNG')
        print(f'Saved Android foreground: {target_path} ({canvas_size}x{canvas_size})')

    # 4. Android Legacy Icons (ic_launcher.png)
    android_legacy_sizes = {
        'mipmap-mdpi': 48,
        'mipmap-hdpi': 72,
        'mipmap-xhdpi': 96,
        'mipmap-xxhdpi': 144,
        'mipmap-xxxhdpi': 192,
    }

    for folder, size in android_legacy_sizes.items():
        legacy_icon = master_icon.resize((size, size), Image.Resampling.LANCZOS)
        target_path = os.path.join(root, 'android', 'app', 'src', 'main', 'res', folder, 'ic_launcher.png')
        legacy_icon.save(target_path, format='PNG')
        print(f'Saved Android legacy icon: {target_path} ({size}x{size})')

    # 5. iOS AppIcon set
    ios_dir = os.path.join(root, 'ios', 'Runner', 'Assets.xcassets', 'AppIcon.appiconset')
    ios_sizes = [
        ('Icon-App-20x20@1x.png', 20),
        ('Icon-App-20x20@2x.png', 40),
        ('Icon-App-20x20@3x.png', 60),
        ('Icon-App-29x29@1x.png', 29),
        ('Icon-App-29x29@2x.png', 58),
        ('Icon-App-29x29@3x.png', 87),
        ('Icon-App-40x40@1x.png', 40),
        ('Icon-App-40x40@2x.png', 80),
        ('Icon-App-40x40@3x.png', 120),
        ('Icon-App-60x60@2x.png', 120),
        ('Icon-App-60x60@3x.png', 180),
        ('Icon-App-76x76@1x.png', 76),
        ('Icon-App-76x76@2x.png', 152),
        ('Icon-App-83.5x83.5@2x.png', 167),
        ('Icon-App-1024x1024@1x.png', 1024),
    ]

    for filename, size in ios_sizes:
        ios_icon = master_icon.resize((size, size), Image.Resampling.LANCZOS)
        target_path = os.path.join(ios_dir, filename)
        ios_icon.save(target_path, format='PNG')
        print(f'Saved iOS icon: {target_path} ({size}x{size})')

    # 6. macOS AppIcon set
    macos_dir = os.path.join(root, 'macos', 'Runner', 'Assets.xcassets', 'AppIcon.appiconset')
    macos_sizes = [
        ('app_icon_16.png', 16),
        ('app_icon_32.png', 32),
        ('app_icon_64.png', 64),
        ('app_icon_128.png', 128),
        ('app_icon_256.png', 256),
        ('app_icon_512.png', 512),
        ('app_icon_1024.png', 1024),
    ]

    for filename, size in macos_sizes:
        macos_icon = master_icon.resize((size, size), Image.Resampling.LANCZOS)
        target_path = os.path.join(macos_dir, filename)
        macos_icon.save(target_path, format='PNG')
        print(f'Saved macOS icon: {target_path} ({size}x{size})')

    # 7. Web icons
    web_dir = os.path.join(root, 'web')
    web_icons_dir = os.path.join(web_dir, 'icons')
    if os.path.exists(web_icons_dir):
        master_icon.resize((192, 192), Image.Resampling.LANCZOS).save(os.path.join(web_icons_dir, 'Icon-192.png'), format='PNG')
        master_icon.resize((512, 512), Image.Resampling.LANCZOS).save(os.path.join(web_icons_dir, 'Icon-512.png'), format='PNG')
        # Maskable icons: safe zone scaled like Android adaptive icon
        for s, name in [(192, 'Icon-maskable-192.png'), (512, 'Icon-maskable-512.png')]:
            c = Image.new('RGBA', (s, s), (255, 255, 255, 255))
            h = int(round(s * (210.0 / 432.0)))
            w = int(round(cw * (h / ch)))
            m = cropped_mark.resize((w, h), Image.Resampling.LANCZOS)
            c.alpha_composite(m, ((s - w) // 2, (s - h) // 2))
            c.save(os.path.join(web_icons_dir, name), format='PNG')
        master_icon.resize((48, 48), Image.Resampling.LANCZOS).save(os.path.join(web_dir, 'favicon.png'), format='PNG')
        print('Saved web icons and favicon.')

    # 8. Windows app_icon.ico
    win_ico_path = os.path.join(root, 'windows', 'runner', 'resources', 'app_icon.ico')
    if os.path.exists(os.path.dirname(win_ico_path)):
        ico_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
        master_icon.save(win_ico_path, format='ICO', sizes=ico_sizes)
        print(f'Saved Windows icon: {win_ico_path}')

    print('All icons generated successfully!')

if __name__ == '__main__':
    generate_icons()
