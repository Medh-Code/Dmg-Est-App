#Imports
import customtkinter
from tkinter import filedialog
from PIL import Image
import numpy as np
from inference_model import *

#Global Variables
final_list = []
final_img = ""
estimate = ""

#Dictionary of car manufacturers and their models
manufacturers_models = {
    "Acura": [
        "None Selected", "ILX", "TLX", "RLX", "RDX", "MDX", "NSX"
    ],
    "Aston Martin": [
        "None Selected", "Vantage", "DB11", "DBS Superleggera", "Vanquish"
    ],
    "Audi": [
        "None Selected", "A3", "A4", "A5", "A6", "A7", "A8", "Q3", "Q5", "Q7", "Q8", "e-tron", "TT", "R8"
    ],
    "BMW": [
        "None Selected", "2 Series", "3 Series", "4 Series", "5 Series", "7 Series", "8 Series", "X1", "X3", "X5", "X7", "Z4", "i3", "i8"
    ],
    "Buick": [
        "None Selected", "Encore", "Encore GX", "Envision", "Enclave"
    ],
    "Cadillac": [
        "None Selected", "CT4", "CT5", "XT4", "XT5", "XT6", "Escalade"
    ],
    "Chevrolet": [
        "None Selected", "Spark", "Malibu", "Impala", "Bolt EV", "Trax", "Equinox", "Blazer", "Traverse", "Tahoe", "Suburban", "Colorado", "Silverado", "Camaro", "Corvette"
    ],
    "Chrysler": [
        "None Selected", "300", "Pacifica", "Voyager"
    ],
    "Dodge": [
        "None Selected", "Charger", "Durango", "Hornet"
    ],
    "Ford": [
        "None Selected", "Fiesta", "Focus", "Fusion", "Mustang", "EcoSport", "Escape", "Edge", "Explorer", "Expedition", "Ranger", "F-150", "Super Duty"
    ],
    "Genesis": [
        "None Selected", "G70", "G80", "G90", "GV70", "GV80"
    ],
    "GMC": [
        "None Selected", "Terrain", "Acadia", "Yukon", "Canyon", "Sierra"
    ],
    "Honda": [
        "None Selected", "Fit", "Civic", "Accord", "HR-V", "CR-V", "Passport", "Pilot", "Odyssey", "Ridgeline"
    ],
    "Hyundai": [
        "None Selected", "Accent", "Elantra", "Sonata", "Veloster", "Kona", "Tucson", "Santa Fe", "Palisade", "Venue", "Ioniq"
    ],
    "Infiniti": [
        "None Selected", "QX50", "QX55", "QX60", "QX80"
    ],
    "Jeep": [
        "None Selected", "Renegade", "Compass", "Cherokee", "Grand Cherokee", "Wrangler", "Gladiator"
    ],
    "Kia": [
        "None Selected", "Rio", "Forte", "Optima", "Stinger", "Soul", "Seltos", "Sportage", "Sorento", "Telluride", "Carnival"
    ],
    "Land Rover": [
        "None Selected", "Range Rover", "Range Rover Sport", "Range Rover Velar", "Range Rover Evoque", "Discovery", "Discovery Sport", "Defender"
    ],
    "Lexus": [
        "None Selected", "IS", "ES", "GS", "LS", "UX", "NX", "RX", "GX", "LX", "RC", "LC"
    ],
    "Lincoln": [
        "None Selected", "Corsair", "Nautilus", "Aviator", "Navigator"
    ],
    "Mazda": [
        "None Selected", "Mazda3", "Mazda6", "CX-3", "CX-30", "CX-5", "CX-9", "MX-5 Miata"
    ],
    "Mercedes-Benz": [
        "None Selected", "A-Class", "C-Class", "E-Class", "S-Class", "CLA", "CLS", "GLA", "GLB", "GLC", "GLE", "GLS", "G-Class", "SL", "AMG GT"
    ],
    "Mitsubishi": [
        "None Selected", "Mirage", "Mirage G4", "Outlander Sport", "Outlander", "Eclipse Cross"
    ],
    "Nissan": [
        "None Selected", "Versa", "Sentra", "Altima", "Maxima", "Leaf", "Kicks", "Rogue", "Murano", "Pathfinder", "Armada", "Frontier", "Titan", "370Z", "GT-R"
    ],
    "Porsche": [
        "None Selected", "718 Boxster", "718 Cayman", "911", "Panamera", "Macan", "Cayenne", "Taycan"
    ],
    "RAM": [
        "None Selected", "1500", "2500", "3500", "ProMaster", "ProMaster City"
    ],
    "Subaru": [
        "None Selected", "Impreza", "Legacy", "WRX", "BRZ", "Crosstrek", "Forester", "Outback", "Ascent"
    ],
    "Tesla": [
        "None Selected", "Model S", "Model 3", "Model X", "Model Y"
    ],
    "Toyota": [
        "None Selected", "Yaris", "Corolla", "Camry", "Avalon", "86", "Supra", "C-HR", "RAV4", "Highlander", "4Runner", "Sequoia", "Land Cruiser", "Sienna", "Tacoma", "Tundra", "Prius"
    ],
    "Volkswagen": [
        "None Selected", "Golf", "Jetta", "Passat", "Arteon", "Tiguan", "Atlas", "ID.4"
    ],
    "Volvo": [
        "None Selected", "S60", "S90", "V60", "V90", "XC40", "XC60", "XC90"
    ]
}

#UI Application
def user_application():
    global final_list
    global final_img
    global manufacturers_models
    global estimate

    customtkinter.set_appearance_mode("Light") 
    customtkinter.set_default_color_theme(r"red.json") #red color theme

    app = customtkinter.CTk() 
    app.wm_title("Claim Companion")
    app.geometry("1300x700") 

    #Submit button function
    def submit_info():
        global final_list
        global final_img
        global estimate

        #Checks if the user has filled in all fields correctly
        if menu_carmanu.get() == "None Selected" or menu_car_model.get() == "None Selected" or entry_caryear.get() == "" or entry_caryear.get().isnumeric() == False or len(entry_caryear.get()) != 4: 
            error = customtkinter.CTkInputDialog(text = "Input Error!\nPlease fill in all fields correctly.", title="Error")
            error.get_input()

        else: #all fields filled correctly, proceed to get estimate
            final_list.append(menu_carmanu.get())
            final_list.append(menu_car_model.get())
            final_list.append(entry_caryear.get())

            final_list.append(final_img)

        estimate = "" #Reset estimate variable in case of multiple submissions

        estimate = calculate_estimate(analyze_damage(final_img)) #damage analysis and estimate calculation
        
        #Displayed if the Models cannot provide an estimate or have low confidence
        if estimate == "The damage is too severe to estimate the cost. Please consult a professional for a detailed assessment." or estimate == "Damage not detected, please try again from a different angle or with a clearer image.":
            other_label.configure(text=estimate) # Display the message in the other label
        
        else: #Display the estimate results
            detection_string = ""
            for i in range(len(estimate[-1])):
                detection_string += estimate[-1][i] + "  \n" # Concatenate the detected damage types
            detected_label.configure(text = f"  {detection_string}")
            max_label.configure(text="  Max: $" + str(round(estimate[0],2)) + "  ")
            min_label.configure(text="  Min: $" + str(round(estimate[1],2)) + "  ")
            avg_label.configure(text="  Avg: $" + str(round(estimate[2],2)) + "  ") # Display the max estimate

    #Image upload button function
    def upload():
        global img
        global final_list
        global final_img

        final_img = ""
        detected_label.configure(text = "  None  ")
        max_label.configure(text="  Max: None" + "  ")
        min_label.configure(text="  Min: None" + "  ")
        avg_label.configure(text="  Avg: None" + "  ")
        other_label.configure(text="") # Clear the other label

        image_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg;*.jpeg;*.png")])
        
        if len(image_path):
            
            img = Image.open(image_path)
            final_img = np.array(img)

            tk_photo = customtkinter.CTkImage(img, size=(300, 225)) # Load the image for display in the label
            upload_label.configure(image = tk_photo, text="")
            
        else:
            upload_label.configure(text="No image selected")
    
    #Function to change the car models based on the selected manufacturer
    def change_models(x):
        global manufacturers_models

        manufacturer = menu_carmanu.get()
        menu_car_model.configure(values=manufacturers_models.get(manufacturer))


    #UI Layout/Design
    car_info_frame = customtkinter.CTkFrame(master=app) # Create a frame to hold the tabviews side by side
    car_info_frame.grid(row=0, column=0, padx=(100,20), pady=20, sticky="N") # Place the frame in the grid

    make = customtkinter.CTkTabview(master=car_info_frame, height= 150)
    make.pack(padx=20, pady=20)
    make.add("Manufacturer")

    menu_carmanu=customtkinter.CTkOptionMenu(make.tab("Manufacturer"),dropdown_fg_color="light grey", command= change_models,values = ["None Selected", "Acura", "Aston Martin", "Audi", "BMW", "Buick", "Cadillac", "Chevrolet", "Chrysler", "Dodge", "Ford", "Genesis", "GMC", "Honda", "Hyundai", "Infiniti", "Jeep", "Kia", "Land Rover", "Lexus", "Lincoln", "Mazda", "Mercedes-Benz", "Mitsubishi", "Nissan", "Porsche", "RAM", "Subaru", "Tesla", "Toyota", "Volkswagen", "Volvo"])
    menu_carmanu.pack(pady = 20)
#

    model = customtkinter.CTkTabview(master=car_info_frame, height = 150)
    model.pack(padx=20, pady=20)
    model.add("Model")

    menu_car_model=customtkinter.CTkOptionMenu(model.tab("Model"), dropdown_fg_color="light grey", values= ["None Selected"])
    menu_car_model.pack(pady=20)

    # entry_carmake = customtkinter.CTkEntry(model.tab("Model"))
    # entry_carmake.pack(pady=20)
#

    year = customtkinter.CTkTabview(master=car_info_frame, height=150)
    year.pack(padx=20, pady=20)
    year.add("Year")

    label_caryear=customtkinter.CTkLabel(year.tab("Year"), text= "What year is your car?")
    label_caryear.pack(pady=20)

    entry_caryear = customtkinter.CTkEntry(year.tab("Year"))
    entry_caryear.pack(pady=20)

#

    tab2_tab3_frame = customtkinter.CTkFrame(master=app) # Create a frame to hold the tabviews side by side
    tab2_tab3_frame.grid(row=0, column=1, padx=20, pady=20, sticky="N") # Place the frame in the grid

    tab2 = customtkinter.CTkTabview(master=tab2_tab3_frame, height=100)
    tab2.pack(padx=20, pady=20)
    tab2.add("Photo Upload")

    upload_button = customtkinter.CTkButton(tab2.tab("Photo Upload"), text="Upload Image", command=upload)
    upload_button.pack(pady=20)

    upload_label = customtkinter.CTkLabel(tab2.tab("Photo Upload"), text="  No Image Uploaded  ", bg_color="white")
    upload_label.pack(pady = 20)


    tab3 = customtkinter.CTkTabview(master=tab2_tab3_frame, height=100)
    tab3.pack(padx=20, pady=20)
    tab3.add("Submit")

    button = customtkinter.CTkButton(tab3.tab("Submit"), command = submit_info, text = "Get Estimate")
    button.pack(pady = 20)
#

    estimate_frame = customtkinter.CTkFrame(master=app) # Create a frame for the estimate display
    estimate_frame.grid(row=0, column=2, padx=20, pady=20, sticky="N") # Place the frame in the grid

    tab4 = customtkinter.CTkTabview(master=estimate_frame, height=100)
    tab4.pack(pady=20, padx = 20)
    tab4.add("Detected Damage")

    detected_label = customtkinter.CTkLabel(tab4.tab("Detected Damage"), text="  None  ", bg_color="white")
    detected_label.pack()
#

    tab5 = customtkinter.CTkTabview(master=estimate_frame, height=100)
    tab5.pack(pady=20, padx = 20)
    tab5.add("Estimate $")

    avg_label = customtkinter.CTkLabel(tab5.tab("Estimate $"), text="  Avg $: None  ", bg_color="white")
    avg_label.pack(pady=5) 
    max_label = customtkinter.CTkLabel(tab5.tab("Estimate $"), text="  Max $: None  ", bg_color="white")
    max_label.pack(pady=5) 
    min_label = customtkinter.CTkLabel(tab5.tab("Estimate $"), text="  Min $: None  ", bg_color="white")
    min_label.pack(pady=5)
    
    other_label = customtkinter.CTkLabel(tab5.tab("Estimate $"), text="" )
    other_label.pack(pady=5)
    
    app.mainloop()
