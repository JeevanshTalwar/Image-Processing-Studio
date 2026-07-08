import cv2

# Function for wheter continue Editing or not
def continue_editing():
    user = input("Would you like to continue editing this image? (yes/no): ")
    return user.lower() == "yes"

# Function for Points
def points():
    width_start = int(input("Enter the Starting Width(in Pixels): "))
    height_start = int(input("Enter the Starting Height(in Pixels): "))
    width_end = int(input("Enter the End Width(in Pixels): "))
    height_end = int(input("Enter the End Height(in Pixels): "))
    return width_start,height_start,width_end,height_end

# Function for Colour
def shape_colour():
    print("\nAvailable Colours")
    print(" 1.) Red")
    print(" 2.) Green")
    print(" 3.) Blue")
    colour = int(input("Enter any one of the above Choices: "))
    
    if (colour == 1):
        return (0,0,255)
    elif (colour == 2):
        return (0,255,0)
    elif (colour == 3):
        return (255,0,0)
    else:
        print("Invalid Choice")
        
    return (255,255,255)

# Function for Thickness
def shape_thickness():
    thickness = int(input("Enter border thickness (-1 for filled shape): "))
    return thickness

print("\n---------------------------------------------Welcome to Image Processing Studio---------------------------------------------\n")

# image address as input......
image_address = input("Enter the complete Address of Photo: ")

image = cv2.imread(image_address)

# Checking if image loaded or not......
if image is None:
    print("Failed to load image....")
    exit()

else:
    print("Image Loaded Successfully....")

original_image = image.copy()

until = True

while (until == True):
    print("Available Editing Tools: ")
    print(" 1.) Image -> Grayscale")
    print(" 2.) Image -> Blur")
    print(" 3.) Detect Edges in Images")
    print(" 4.) Rotate Image")
    print(" 5.) Resize Image")
    print(" 6.) Draw a Shape (Rectangle/Circle/Line)")
    print(" 7.) Add Text on Image")
    print(" 8.) Flip Image")
    print(" 9.) Save Edited Image")
    print(" 10.) Reset Image")
    print(" 11.) Exit\n")
    
    choice = int(input("Please Enter any one of the above choices: "))
    print()
    
    # Grayscale Conversion
    if (choice == 1):
        if len(image.shape) == 2:
            print("Image is already grayscale.")
            cv2.imshow("Grayscale image",image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            if not continue_editing():
                until = False
                
        else:
            image = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
            print("Press any Key on Keyboard to Close the Window!")
            cv2.imshow("Grayscale image",image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            if not continue_editing():
                until = False
        
    # Blur Image
    elif (choice == 2):
        image = cv2.GaussianBlur(image,(7,7),5)
        print("Press any Key on Keyboard to Close the Window!")
        cv2.imshow("Blurred Image",image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        if not continue_editing():
            until = False
    
    # Detect Edges
    elif (choice == 3):
        if len(image.shape) == 2:
            print("Image is already grayscale.")
            canny_edge = cv2.Canny(image,50,150)
            print("Press any Key on Keyboard to Close the Window!")
            cv2.imshow("Detected Eges",canny_edge)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            if not continue_editing():
                until = False
                
        else:
            gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
            canny_edge = cv2.Canny(gray,50,150)
            print("Press any Key on Keyboard to Close the Window!")
            cv2.imshow("Detected Edges",canny_edge)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            if not continue_editing():
                until = False
        
    # Rotate the Image
    elif (choice == 4):
        width = image.shape[1]
        height = image.shape[0]
        angle = int(input("Enter the angle: "))
        rotation = cv2.getRotationMatrix2D((width//2,height//2),angle,1.0)
        image = cv2.warpAffine(image,rotation,(width,height))
        cv2.imshow("Rotated Image",image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        if not continue_editing():
            until = False
        
    # Resize Image
    elif (choice == 5):
        print("Your current Width and Height is ",image.shape[1],",",image.shape[0], " respectively in pixels\n")
        width = int(input("Enter the new Width: "))
        height = int(input("Enter the new Height: "))
        image = cv2.resize(image,(width,height))
        cv2.imshow("Resized Image",image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        if not continue_editing():
            until = False
        
    # Draw a Shape
    elif (choice == 6):
        print("Available Shapes: ")
        print(" 1.) Rectangle")
        print(" 2.) Circle")
        print(" 3.) Line")
        new_choice = int(input("\nEnter one of the above Choices: "))
        height = image.shape[0]
        width = image.shape[1]
        
        # Rectangle
        if (new_choice == 1):
            print("Your current Width and Height is ",width,",",height, " respectively in pixels\n")
            print("Center of the Image is (width,height): ", width//2,height//2)
            width_start, height_start, width_end, height_end = points()
            colour = shape_colour()
            thickness = shape_thickness()
            cv2.rectangle(image,(width_start,height_start),(width_end,height_end),colour,thickness)
            cv2.imshow("Drawn Rectangle",image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            if not continue_editing():
                until = False
                
        # Circle
        elif (new_choice == 2):
            radius = int(input("Enter Radius of the Circle: "))
            colour = shape_colour()
            thickness = shape_thickness()
            cv2.circle(image,(width//2,height//2),radius,colour,thickness)
            cv2.imshow("Drawn Circle",image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            if not continue_editing():
                until = False
                
        # Line
        elif (new_choice == 3):
            print("Your current Width and Height is ",width,",",height, " respectively in pixels\n")
            print("Center of the Image is (width,height): ", width//2,height//2)
            width_start, height_start, width_end, height_end = points()
            colour = shape_colour()
            thickness = shape_thickness()
            cv2.line(image,(width_start,height_start),(width_end,height_end),colour,thickness)
            cv2.imshow("Drawn Line",image)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
            if not continue_editing():
                until = False
        
        else:
            print("Invalid Choice")
            continue
            
    # Add Text on Image
    elif (choice == 7):
        text = input("Enter the text to add: ")
        x = int(input("Enter X coordinate (in Pixels): "))
        y = int(input("Enter Y coordinate (in Pixels): "))
        text_colour = shape_colour()
        text_thickness = int(input("Enter text thickness: "))
        font_scale = float(input("Enter font size (e.g. 0.5, 1, 2): "))
        cv2.putText(image,text,(x, y),cv2.FONT_HERSHEY_SIMPLEX,font_scale,text_colour,text_thickness)
        cv2.imshow("Image with Text", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        if not continue_editing():
            until = False
    
    # Flip Image
    elif (choice == 8):
        print("Available Flip Options:")
        print(" 1.) Horizontal Flip")
        print(" 2.) Vertical Flip")
        print(" 3.) Both")
        flip = int(input("Enter one of the Above Choice: "))
        if (flip == 1):
            image = cv2.flip(image,1)
        elif (flip == 2):
            image = cv2.flip(image,0)
        elif (flip == 3):
            image = cv2.flip(image,-1)
        else:
            print("Invalid Choice")
            continue
        cv2.imshow("Flipped Image", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        if not continue_editing():
            until = False
            
    # Save Edited Image
    elif (choice == 9):
        final_address = input("Enter a name for the edited image (with extension): ")
        if "." not in final_address:
            final_address += ".png"
        if cv2.imwrite(final_address, image):
            print("Image saved successfully!")
        else:
            print("Failed to save image.")
        if not continue_editing():
            until = False
    
    # Reset Image
    elif (choice == 10):
        image = original_image.copy()
        print("Image reset successfully.")
        cv2.imshow("Reset Image",image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    
    # Exit
    elif (choice == 11):
        until = False
        
    else:
        print("Invalid choice. Please try again.")
        
print("\n-----------------------------------------Thank You for Using Image Processing Studio-----------------------------------------\n")
print("\n------------------------------------------------Developed By:  Jeevansh Talwar-------------------------------------------------")
