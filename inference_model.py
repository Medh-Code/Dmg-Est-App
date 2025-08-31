#Imports
from inference_sdk import InferenceHTTPClient
from PIL import Image
from base64 import b64decode
import numpy as np

#API
client = InferenceHTTPClient(
    api_url="https://detect.roboflow.com",
    api_key="Not sharing API key publicly."
)

#Functions
def analyze_damage(image): #Takes in an image and returns the damage severity and type

    image1 = Image.fromarray(image)

    result = client.run_workflow(
        workspace_name="medhanshs-workspace-okjyv",
        workflow_id="custom-workflow-2",
        images={
            "image": image1
        },
        use_cache=True # cache workflow definition for 15 minutes
    )

    damage_severity = result[0]["severity"]["predictions"] #Result from model is a dict, the "path" to the severity value
    sev_num = len(damage_severity)
    damage_type = result[0]["damage_type"]["predictions"] #path to the damage type value
    type_num = len(damage_type)
    
    #for debugging/error purposes
    if sev_num == 0 or type_num == 0: 
        print(damage_severity, damage_type)
        return "Damage not detected"

    #Gets the values from the dictionaries
    sev_instances = []
    for i in range(sev_num):
        sev_instances.append(damage_severity[i]["class"])

    type_instances = []
    for i in range(type_num):
        type_instances.append(damage_type[i]["class"])

    return sev_instances, type_instances
   

def calculate_estimate(data): #calclates the estimate based on the damage severity and type
    
    if data == "Damage not detected":
        return "Damage not detected, please try again from a different angle or with a clearer image."

    type_instances = data[1]
    sev_instances = data[0]

    #With more resources, this can be replaced with a database or an API call to get the prices and labor rates
    severity_multipliers = { 
        "minor": [0.25,0.49],
        "moderate": [0.5,1],
        "severe": [1.01,1.5]
    }

    #Very rough estimates of each part's price (in USD)
    type_price_map = {
        "Front-windscreen-damage": 550,
        "Headlight-damage": 300,
        "Rear-windscreen-Damage": 500,
        "Runningboard-Damage": 650,
        "Sidemirror-Damage": 400,
        "Taillight-Damage": 300,
        "bonnet-dent": 500, 
        "boot-dent": 500,
        "doorouter-dent": 600,
        "fender-dent": 750,
        "front-bumper-dent": 750,
        "quarter-panel-dent": 750,
        "rear-bumper-dent": 750,
        "roof-dent": 750,
    }
    
    max_estimate = 0 # Initialize the max estimate to 0
    min_estimate = 0 # Initialize the minimum estimate to 0
    avg_estimate = 0 # Initialize the average estimate to 0

    if "severe" in sev_instances:
        return "The damage is too severe to estimate the cost. Please consult a professional for a detailed assessment."

    for i in range(len(type_instances)):
        
        damage_type = type_instances[i]
        try:
            severity = sev_instances[i]
        except:
            severity = "moderate" # Default severity if there is a mismatch in instances
        
        # Get the price for the damage type
        try:
            max_price = type_price_map[damage_type]
        except:
            print("error, part not found:", damage_type)


        sev_ranges = severity_multipliers[severity]

        max_estimate += max_price*sev_ranges[1] # Multiply the price by the severity multiplier
        min_estimate += max_price*sev_ranges[0] # Multiply the price by the severity multiplier
    
    max_estimate = max_estimate*2 # Round the max estimate to 2 decimal places
    avg_estimate = (max_estimate + min_estimate) / 2 # Calculate the average estimate

    return [max_estimate, min_estimate, avg_estimate, type_instances]
