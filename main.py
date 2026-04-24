import svgwrite

def text_to_svg(prompt, filename="result.svg"):
    dwg = svgwrite.Drawing(filename, profile='tiny', size=(200, 200))
    # Simple mapping logic: 'red circle' -> red circle at center
    elements = prompt.lower().split(',')
    
    for i, elem in enumerate(elements):
        color = "blue" if "blue" not in elem else "red" if "red" in elem else "black"
        shape = "circle" if "circle" in elem else "rect"
        # Offset elements so they don't overlap
        dwg.add(dwg.circle(center=(50 + i*50, 100), r=20, fill=color) 
                 if shape == "circle" else 
                 dwg.rect(insert=(50 + i*50, 80), size=(40, 40), fill=color))
    
    dwg.save()
    print(f"SVG saved as {filename}")

if __name__ == "__main__":
    text_to_svg("red circle, blue rect, black circle")