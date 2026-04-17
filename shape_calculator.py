import geometry_utils

def main():
    # Fonksiyon haritası
    operations = {
        "circle_area": geometry_utils.circle_area,
        "circle_perimeter": geometry_utils.circle_perimeter,
        "rectangle_area": geometry_utils.rectangle_area,
        "rectangle_perimeter": geometry_utils.rectangle_perimeter,
        "triangle_area": geometry_utils.triangle_area
    }

    print("Available shapes: circle, rectangle, triangle")
    print("Available calculations: _area, _perimeter (e.g., circle_area)")
    
    op_input = input("Enter the operation you want to perform: ").strip().lower()

    if op_input in operations:
        try:
            if "circle" in op_input:
                r = float(input("Enter radius: "))
                result = operations[op_input](r)
            elif "rectangle" in op_input:
                w = float(input("Enter width: "))
                h = float(input("Enter height: "))
                result = operations[op_input](w, h)
            elif "triangle" in op_input:
                b = float(input("Enter base: "))
                h = float(input("Enter height: "))
                result = operations[op_input](b, h)
            
            print(f"Result: {result:.2f}")
            
        except ValueError as e:
            if "strictly positive" in str(e):
                print(f"Input Error: {e}")
            else:
                print("Input Error: Please enter numerical values.")
    else:
        print("Invalid operation selection.")

if __name__ == "__main__":
    main()