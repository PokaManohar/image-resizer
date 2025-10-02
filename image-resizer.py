import os
from PIL import Image

image_folder = input("Enter the foldername eg: 'original_images' or paste the path here eg: 'C:/Users/HP/OneDrive/Desktop/Elevate Labs/task 7/original_images': ")
output_folder = 'resized_images'
width, height = int(input("Enter the width: ")), int(input("Enter the height: "))
new_size = (width,height)
output_format = 'PNG'

def resized_images_in_batch():
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created output folder: {output_folder}")

    if not os.path.exists(image_folder):
        print(f"Error: Source folder '{image_folder}' not found. Please create it and add images.")
        return
    print(f"Starting batch resize for images in: {image_folder}")

    for filename in os.listdir(image_folder):
        input_path = os.path.join(image_folder, filename)
        if os.path.isdir(input_path):
            continue
        try:
            img = Image.open(input_path)
            resized_img = img.resize(new_size)
            base, ext = os.path.splitext(filename)

            if output_format:
                output_filename = f"{base}_resized.{output_format.lower()}"
                save_formate = output_format
            else:
                output_filename = f"{base}_resized{ext}"
                save_formate = img.format if img.format else 'PNG'
            output_path = os.path.join(output_folder, output_filename)
            resized_img.save(output_path, format=save_formate)
            print(f"Successfully processed: {filename} -> Saved as: {output_filename}")
        except FileNotFoundError:
            print(f"Skipping: {filename} - File not found (should not happen in os.lisdir loop).")
        except Exception as e:
            print(f"Skipping: {filename} - Could not process (Error: {e})")

if __name__ == '__main__':
    resized_images_in_batch()
    print("\nBatch resizing completed.")