"""
Image Manipulation Tool

A GUI application for applying various image processing effects including:
- Pixel sorting by different criteria
- Voronoi pattern generation
- Row/column-based sorting
"""

import numpy as np
from PIL import Image
from scipy.spatial import Voronoi
import random
import cv2
from shapely.geometry import Polygon, box
import tkinter as tk
from tkinter import filedialog, messagebox
import colorsys


# Constants
DEFAULT_VORONOI_POINTS = 4000
LUMINANCE_WEIGHTS = (0.299, 0.587, 0.114)


def sort_pixels_by_color(image_path, output_path, sorting_method):
    """
    Sort all pixels in an image by color using different criteria.
    
    Args:
        image_path (str): Path to input image
        output_path (str): Path to save sorted image
        sorting_method (str): Method to use for sorting ('Mean', 'RGB', 'HSV', 'Luminance')
    """
    try:
        image = Image.open(image_path).convert("RGB")
        width, height = image.size
        pixels = np.array(image)
        
        # Reshape pixels for sorting
        pixels = pixels.reshape((width * height, 3))
        
        # Apply sorting based on selected method
        if sorting_method == "Mean":
            print("Sorting by mean color value")
            sorted_pixels = sorted(pixels, key=lambda p: np.mean(p))
        elif sorting_method == "RGB":
            print("Sorting by RGB values")
            sorted_pixels = sorted(pixels, key=lambda p: (p[0], p[1], p[2]))
        elif sorting_method == "HSV":
            print("Sorting by HSV values")
            sorted_pixels = sorted(pixels, key=lambda p: colorsys.rgb_to_hsv(p[0]/255, p[1]/255, p[2]/255))
        elif sorting_method == "Luminance":
            print("Sorting by luminance")
            sorted_pixels = sorted(pixels, key=lambda p: LUMINANCE_WEIGHTS[0]*p[0] + LUMINANCE_WEIGHTS[1]*p[1] + LUMINANCE_WEIGHTS[2]*p[2])
        else:
            raise ValueError(f"Unknown sorting method: {sorting_method}")
        
        # Convert back to image format and save
        sorted_pixels = np.array(sorted_pixels, dtype=np.uint8)
        sorted_image_array = sorted_pixels.reshape((height, width, 3))
        sorted_image = Image.fromarray(sorted_image_array)
        sorted_image.save(output_path)
        
    except Exception as e:
        raise Exception(f"Error processing image: {str(e)}")

def generate_voronoi_pattern(image_path, output_path, num_points=DEFAULT_VORONOI_POINTS):
    """
    Generate a Voronoi pattern from an image by creating regions and averaging colors.
    
    Args:
        image_path (str): Path to input image
        output_path (str): Path to save Voronoi pattern
        num_points (int): Number of seed points for Voronoi diagram
    """
    try:
        image = Image.open(image_path).convert("RGB")
        width, height = image.size
        pixels = np.array(image)
        
        # Generate random seed points
        points = np.array([(random.randint(0, width-1), random.randint(0, height-1)) 
                          for _ in range(num_points)])
        
        # Create Voronoi diagram
        vor = Voronoi(points)
        voronoi_image = np.zeros_like(pixels)
        image_box = box(0, 0, width, height)
        
        # Process each region
        for region_index in vor.point_region:
            region = vor.regions[region_index]
            if -1 in region or len(region) == 0:
                continue
            
            # Create polygon for region
            polygon_coords = [vor.vertices[i] for i in region]
            polygon = Polygon(polygon_coords).intersection(image_box)
            
            if polygon.is_empty:
                continue
            
            # Fill region with average color
            polygon_coords = np.array(polygon.exterior.coords, dtype=int)
            mask = np.zeros((height, width), dtype=np.uint8)
            cv2.fillPoly(mask, [polygon_coords], 1)
            
            region_colors = pixels[mask == 1]
            if len(region_colors) == 0:
                continue
            
            average_color = np.mean(region_colors, axis=0).astype(int)
            voronoi_image[mask == 1] = average_color
        
        # Save result
        voronoi_image = Image.fromarray(voronoi_image)
        voronoi_image.save(output_path)
        
    except Exception as e:
        raise Exception(f"Error generating Voronoi pattern: {str(e)}")

def sort_pixels_by_row_luminance(image_path, output_path):
    """
    Sort pixels within each row by luminance (brightness).
    
    Args:
        image_path (str): Path to input image
        output_path (str): Path to save sorted image
    """
    try:
        image = Image.open(image_path).convert("RGB")
        width, height = image.size
        pixels = np.array(image)
        
        # Sort each row by luminance (descending order for visual effect)
        for i in range(height):
            pixels[i] = sorted(pixels[i], 
                             key=lambda p: -(LUMINANCE_WEIGHTS[0]*p[0] + 
                                           LUMINANCE_WEIGHTS[1]*p[1] + 
                                           LUMINANCE_WEIGHTS[2]*p[2]))
        
        sorted_image = Image.fromarray(pixels)
        sorted_image.save(output_path)
        
    except Exception as e:
        raise Exception(f"Error sorting by row luminance: {str(e)}")


def sort_pixels_by_column_luminance(image_path, output_path):
    """
    Sort pixels within each column by luminance (brightness).
    
    Args:
        image_path (str): Path to input image
        output_path (str): Path to save sorted image
    """
    try:
        image = Image.open(image_path).convert("RGB")
        width, height = image.size
        pixels = np.array(image)
        
        # Transpose to work with columns as rows
        pixels = np.transpose(pixels, (1, 0, 2))
        
        # Sort each column by luminance (descending order for visual effect)
        for i in range(width):
            pixels[i] = sorted(pixels[i], 
                             key=lambda p: -(LUMINANCE_WEIGHTS[0]*p[0] + 
                                           LUMINANCE_WEIGHTS[1]*p[1] + 
                                           LUMINANCE_WEIGHTS[2]*p[2]))
        
        # Transpose back to original orientation
        pixels = np.transpose(pixels, (1, 0, 2))
        
        sorted_image = Image.fromarray(pixels)
        sorted_image.save(output_path)
        
    except Exception as e:
        raise Exception(f"Error sorting by column luminance: {str(e)}")


# GUI Functions
def select_file():
    """Open file dialog to select an image file."""
    filename = filedialog.askopenfilename(
        title="Select Image File",
        filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff")]
    )
    if filename:
        file_path.set(filename)


def apply_sort_pixels():
    """Apply pixel sorting based on selected method."""
    if not file_path.get():
        messagebox.showerror("Error", "Please select an image file first.")
        return
    
    if not sorting_method.get():
        messagebox.showerror("Error", "Please select a sorting method.")
        return
    
    try:
        output_filename = f"sorted_output_{sorting_method.get()}.jpg"
        sort_pixels_by_color(file_path.get(), output_filename, sorting_method.get())
        result.set(f"Sorted image saved as {output_filename}")
        messagebox.showinfo("Success", f"Image processed successfully!\nSaved as: {output_filename}")
    except Exception as e:
        error_msg = f"Error processing image: {str(e)}"
        result.set(error_msg)
        messagebox.showerror("Error", error_msg)


def apply_generate_voronoi():
    """Generate Voronoi pattern from selected image."""
    if not file_path.get():
        messagebox.showerror("Error", "Please select an image file first.")
        return
    
    try:
        output_filename = "voronoi_output.jpg"
        generate_voronoi_pattern(file_path.get(), output_filename)
        result.set(f"Voronoi image saved as {output_filename}")
        messagebox.showinfo("Success", f"Voronoi pattern generated successfully!\nSaved as: {output_filename}")
    except Exception as e:
        error_msg = f"Error generating Voronoi pattern: {str(e)}"
        result.set(error_msg)
        messagebox.showerror("Error", error_msg)


def apply_per_row():
    """Apply row-wise luminance sorting."""
    if not file_path.get():
        messagebox.showerror("Error", "Please select an image file first.")
        return
    
    try:
        output_filename = "row_sorted_output.jpg"
        sort_pixels_by_row_luminance(file_path.get(), output_filename)
        result.set(f"Row-sorted image saved as {output_filename}")
        messagebox.showinfo("Success", f"Row sorting completed successfully!\nSaved as: {output_filename}")
    except Exception as e:
        error_msg = f"Error processing image: {str(e)}"
        result.set(error_msg)
        messagebox.showerror("Error", error_msg)


def apply_per_column():
    """Apply column-wise luminance sorting."""
    if not file_path.get():
        messagebox.showerror("Error", "Please select an image file first.")
        return
    
    try:
        output_filename = "column_sorted_output.jpg"
        sort_pixels_by_column_luminance(file_path.get(), output_filename)
        result.set(f"Column-sorted image saved as {output_filename}")
        messagebox.showinfo("Success", f"Column sorting completed successfully!\nSaved as: {output_filename}")
    except Exception as e:
        error_msg = f"Error processing image: {str(e)}"
        result.set(error_msg)
        messagebox.showerror("Error", error_msg)


def create_gui():
    """Create and configure the main GUI window."""
    root = tk.Tk()
    root.title("Image Manipulation Tool")
    root.geometry("400x500")
    root.resizable(True, True)
    
    # Global variables for GUI state
    global file_path, result, sorting_method
    file_path = tk.StringVar()
    result = tk.StringVar()
    sorting_method = tk.StringVar(value="Mean")  # Default selection
    
    # File selection section
    file_frame = tk.Frame(root)
    file_frame.pack(pady=10, padx=10, fill=tk.X)
    
    tk.Label(file_frame, text="Select Image File:", font=("Arial", 12, "bold")).pack(anchor=tk.W)
    
    path_frame = tk.Frame(file_frame)
    path_frame.pack(fill=tk.X, pady=5)
    
    tk.Entry(path_frame, textvariable=file_path, state="readonly").pack(side=tk.LEFT, fill=tk.X, expand=True)
    tk.Button(path_frame, text="Browse", command=select_file, 
              relief="raised", borderwidth=2, font=("Arial", 9, "bold")).pack(side=tk.RIGHT, padx=(5, 0))
    
    # Sorting options section
    sorting_frame = tk.LabelFrame(root, text="Pixel Sorting Options", font=("Arial", 10, "bold"))
    sorting_frame.pack(pady=10, padx=10, fill=tk.X)
    
    tk.Label(sorting_frame, text="Choose sorting method:").pack(anchor=tk.W, pady=5)
    
    for method in ["Mean", "RGB", "HSV", "Luminance"]:
        tk.Radiobutton(sorting_frame, text=method, variable=sorting_method, value=method).pack(anchor=tk.W)
    
    tk.Button(sorting_frame, text="Sort Pixels by Color", command=apply_sort_pixels, 
              relief="raised", borderwidth=2, font=("Arial", 9, "bold"), pady=5).pack(fill=tk.X, pady=5)
    
    # Other effects section
    effects_frame = tk.LabelFrame(root, text="Other Effects", font=("Arial", 10, "bold"))
    effects_frame.pack(pady=10, padx=10, fill=tk.X)
    
    tk.Button(effects_frame, text="Generate Voronoi Pattern", command=apply_generate_voronoi,
              relief="raised", borderwidth=2, font=("Arial", 9, "bold"), pady=5).pack(fill=tk.X, pady=2)
    tk.Button(effects_frame, text="Sort by Rows (Y-Axis)", command=apply_per_row,
              relief="raised", borderwidth=2, font=("Arial", 9, "bold"), pady=5).pack(fill=tk.X, pady=2)
    tk.Button(effects_frame, text="Sort by Columns (X-Axis)", command=apply_per_column,
              relief="raised", borderwidth=2, font=("Arial", 9, "bold"), pady=5).pack(fill=tk.X, pady=2)
    
    # Result display
    result_frame = tk.Frame(root)
    result_frame.pack(pady=10, padx=10, fill=tk.X)
    
    tk.Label(result_frame, text="Status:", font=("Arial", 10, "bold")).pack(anchor=tk.W)
    result_label = tk.Label(result_frame, textvariable=result, wraplength=350, justify=tk.LEFT, 
                           fg="green", font=("Arial", 9))
    result_label.pack(anchor=tk.W, pady=5)
    
    return root


def main():
    """Main function to run the application."""
    try:
        root = create_gui()
        root.mainloop()
    except Exception as e:
        print(f"Error starting application: {str(e)}")


if __name__ == "__main__":
    main()