# Image Resizer Script

This project provides a Python script to **resize images in bulk** using
the Pillow (`PIL`) library.

## 📂 Project Files

-   `image-resizer.py` → Main script to resize images in batch.

------------------------------------------------------------------------

## ⚙️ Requirements

-   Python 3.x
-   Pillow library

Install Pillow using pip:

``` bash
pip install pillow
```

------------------------------------------------------------------------

## 🚀 Usage

1.  Place your images in a folder (e.g., `original_images`).

2.  Run the script:

    ``` bash
    python image-resizer.py
    ```

3.  Enter the following when prompted:

    -   The path of the folder containing your images\
    -   Desired width and height

4.  The script will create a folder named `resized_images` and save
    resized images there.

------------------------------------------------------------------------

## 📝 Example

``` bash
Enter the foldername eg: 'original_images' or paste the path here: original_images
Enter the width: 800
Enter the height: 600
```

The script will generate resized images as **PNG** files with `_resized`
added to their filenames.

------------------------------------------------------------------------

## 📜 License

This project is licensed under the MIT License.
