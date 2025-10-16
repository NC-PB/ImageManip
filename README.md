# 🎨 Image Manipulation Tool

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![GUI](https://img.shields.io/badge/GUI-Tkinter-orange.svg)](https://docs.python.org/3/library/tkinter.html)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.12.0-red.svg)](https://opencv.org/)

A powerful and intuitive Python GUI application for applying creative image processing effects. Transform your images with pixel sorting algorithms, Voronoi patterns, and luminance-based manipulations.

## ✨ Features

### 🎯 Pixel Sorting Algorithms
- **Mean Color Sorting**: Sort pixels based on average RGB values
- **RGB Channel Sorting**: Individual red, green, and blue channel sorting
- **HSV Color Space**: Sort by hue, saturation, and value
- **Luminance Sorting**: Sort by perceived brightness

### 🔮 Advanced Effects
- **Voronoi Pattern Generation**: Create stunning geometric patterns with configurable seed points
- **Row-wise Sorting**: Sort pixels horizontally by luminance
- **Column-wise Sorting**: Sort pixels vertically by luminance

### 🖥️ User Interface
- Clean, modern GUI with intuitive controls
- Real-time progress feedback
- Support for multiple image formats (JPG, PNG, BMP, GIF, TIFF)
- Error handling with user-friendly messages

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ImageManip.git
   cd ImageManip
   ```

2. **Install dependencies**
   ```bash
   pip install numpy Pillow scipy opencv-python shapely
   ```

3. **Run the application**
   ```bash
   python3 ImageManip.py
   ```

## 📖 Usage

1. **Launch the application**
   - Run `python3 ImageManip.py`
   - The GUI window will open

2. **Select an image**
   - Click "Browse" to select your input image
   - Supported formats: JPG, JPEG, PNG, BMP, GIF, TIFF

3. **Choose an effect**
   - **Pixel Sorting**: Select a sorting method (Mean, RGB, HSV, Luminance) and click "Sort Pixels by Color"
   - **Voronoi Pattern**: Click "Generate Voronoi Pattern" for geometric art
   - **Axis Sorting**: Use "Sort by Rows" or "Sort by Columns" for directional effects

4. **View results**
   - Processed images are saved in the same directory
   - Success messages show the output filename

## 🎨 Effect Examples

### Pixel Sorting
Transform your images into abstract art by sorting pixels based on different color properties:
- Creates flowing, liquid-like effects
- Maintains color palette while reorganizing spatial distribution

### Voronoi Patterns
Generate geometric cellular patterns:
- Configurable number of seed points (default: 4000)
- Each cell colored with the average of the original region
- Creates mosaic-like artistic effects

### Luminance Sorting
Organize pixels by brightness:
- Row sorting creates horizontal gradients
- Column sorting creates vertical gradients
- Preserves overall image structure while adding artistic flair

## 🛠️ Technical Details

### Dependencies
```
numpy>=2.2.6      # Array operations and mathematical functions
Pillow>=11.3.0    # Image processing and file I/O
scipy>=1.16.2     # Voronoi diagram generation
opencv-python>=4.12.0  # Computer vision operations
shapely>=2.1.2    # Geometric operations
```

### Architecture
- **Core Processing**: NumPy arrays for efficient pixel manipulation
- **GUI Framework**: Tkinter for cross-platform interface
- **Image Handling**: PIL/Pillow for robust format support
- **Geometric Computing**: Shapely and SciPy for advanced operations

### Performance
- Optimized for images up to 4K resolution
- Memory-efficient pixel processing
- Progress feedback for long operations

## 📁 Project Structure


```
ImageManip/
├── ImageManip.py          # Main application file
├── README.md              # This file
├── LICENSE                # MIT License
└── output/                # Generated images (created automatically)
    ├── sorted_output_*.jpg
    ├── voronoi_output.jpg
    ├── row_sorted_output.jpg
    └── column_sorted_output.jpg
```

## 🔧 Configuration

### Voronoi Points
Modify the number of seed points for Voronoi patterns:
```python
DEFAULT_VORONOI_POINTS = 4000  # Increase for more detail, decrease for larger cells
```

### Luminance Weights
Adjust luminance calculation weights:
```python
LUMINANCE_WEIGHTS = (0.299, 0.587, 0.114)  # Standard ITU-R BT.709 weights
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/amazing-feature`)
3. **Commit your changes** (`git commit -m 'Add amazing feature'`)
4. **Push to the branch** (`git push origin feature/amazing-feature`)
5. **Open a Pull Request**

### Ideas for Contributions
- Additional sorting algorithms
- New visual effects
- Performance optimizations
- UI/UX improvements
- Batch processing capabilities
- Command-line interface

## 🐛 Known Issues

- Large images (>10MP) may take several seconds to process
- Voronoi generation is computationally intensive for high point counts
- Memory usage scales with image size

## 📋 Roadmap

- [ ] Batch processing multiple images
- [ ] Custom color space definitions
- [ ] Real-time preview
- [ ] Undo/Redo functionality
- [ ] Plugin system for custom effects
- [ ] Command-line interface
- [ ] Web-based version

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **NumPy** team for powerful array operations
- **PIL/Pillow** contributors for image processing capabilities
- **OpenCV** community for computer vision tools
- **SciPy** developers for scientific computing functions
- **Shapely** maintainers for geometric operations

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/yourusername/ImageManip/issues) page
2. Create a new issue with detailed information
3. Include sample images and error messages when applicable

---

<div align="center">

**Made with ❤️ for the creative coding community**

[⭐ Star this repository](https://github.com/yourusername/ImageManip) if you found it helpful!

</div>