The concept/goal of this application is to explore how Vision AI can be used to enhance user experience in vehicle repairs. 
Computer Vision Models can improve cost estimate accuracies, proving beneficial for customers of:
- Insurance Companies
- Independent Repair Shops
- Dealerships
- Etc.
Additionally, an application of this form provides instant results to the customer at any time. A fully developed, polished version of this application can reduce claim estimation times for insurance companies, improving their customer experience and satisfaction.

**How it Works**
The UI is created using customtkinter, a version of tkinter. The user enters only some information (make, model, year) and submits a photo of the damaged vehicle. Using the photo provided, there are two Computer Vision Models that identify the severity and type of damage. The models were trained through roboflow with public datasets, having mAPs of 87.6% and 82.9%. The type and severity values returned by the models go through simple cost algorithms for a rough estimation. (The next step of development would be to use a parts cost database and location based labor rates for higher accuracy of repair estimates). The UI then displays the estimation back to user, providing a range of max, min, and average potential cost.

**Demo Video is attached with the files**
