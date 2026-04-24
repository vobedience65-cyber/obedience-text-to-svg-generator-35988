# Text-to-SVG-Generator

A lightweight Python utility to programmatically generate SVG vector graphics from text-based prompts.

# Building a Text-to-SVG Generator with Python

Scalable Vector Graphics (SVG) are essential for modern UI/UX design because they maintain resolution independence. While many AI models output raster images (PNG/JPG), generating SVGs directly from text requires a different approach: translating descriptive prompts into XML-based coordinate systems.

### The Technical Approach

To build a lightweight generator, we can leverage the `svgwrite` library. The logic follows a mapping system where specific keywords trigger the generation of geometric primitives. For a more advanced version, integrating an LLM (like GPT-4o) to output SVG code directly is the industry standard, but a programmatic generator ensures deterministic output and faster rendering.

### Core Implementation

The following implementation demonstrates a modular generator that parses a prompt and creates a corresponding SVG file. It handles basic shapes, colors, and positioning.

```python
import svgwrite

class SVGGenerator:
    def __init__(self, filename="output.svg"):
        self.dwg = svgwrite.Drawing(filename, profile='tiny')

    def add_element(self, shape, x, y, color="black", size=50):
        if shape == "circle":
            self.dwg.add(self.dwg.circle(center=(x, y), r=size/2, fill=color))
        elif shape == "rect":
            self.dwg.add(self.dwg.rect(insert=(x, y), size=(size, size), fill=color))

    def save(self):
        self.dwg.save()
```

### Optimization Tips

1. **ViewBox Scaling**: Always define a `viewBox` to ensure the SVG scales correctly across different screen sizes.
2. **Path Optimization**: For complex shapes, use `<path>` elements with cubic Bézier curves instead of multiple circles or rectangles to reduce file size.
3. **CSS Integration**: Move styles (fill, stroke) to an internal `<style>` block to make the SVG easier to manipulate via JavaScript.

This architecture allows for easy expansion into a full API where a frontend sends a JSON payload of requested shapes and positions, and the backend returns a raw SVG string.