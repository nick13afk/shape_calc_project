from shapecalc.shapes import Circle, Rectangle

def get_number(prompt):
    return float(input(prompt))

def run_once():
    choice = input("Choose shape: ").strip().lower()

    if choice == "circle":
        r = get_number("Enter radius: ")
        c = Circle(r) 
        return c.area() 

    if choice == "rectangle":
        x = get_number("Enter width: ")
        y = get_number("Enter height: ")
        rect = Rectangle(x, y)
        return rect.area()
    return None