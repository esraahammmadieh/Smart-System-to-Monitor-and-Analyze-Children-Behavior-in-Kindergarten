# Smart-System-to-Monitor-and-Analyze-Children-Behavior-in-Kindergarten
YOLO-based model for detecting classroom behaviors (hand-raising, reading, writing) with high accuracy.


---

##  Setup Instructions

###  Prepare your Colab Notebook
1. Open `notebook.ipynb`.  
2. **Cell 3:** This cell contains a link that needs your personal authentication token (`auth`).  
   ```python
   # Cell 3: Set your auth token
   my_authtoken_for_colab = "<YOUR_PERSONAL_AUTH_TOKEN>"
   Replace <YOUR_PERSONAL_AUTH_TOKEN> with your own Colab/pyngrok token.
This token is required for creating a public URL to your Flask app.

Run Cell 3 to generate the public URL.

Copy the resulting URL; you will need it in the next step.
3. Update main.py and front-end

Open main.py and interface/script.js.

Replace the placeholder URL with the URL generated from Cell 4:

main.py

COLAB_API_URL = "<PASTE_YOUR_COLAB_URL_HERE>"

frontend_files\Qwen_html_20250728_fu5r8u6yc.html

const colabBaseURL = "<PASTE_YOUR_COLAB_URL_HERE>";


This tells the Flask backend and the front-end where to send video frames for YOLO processing.


4.Install dependencies

Create a virtual environment:

python -m venv venv


Activate it:

.\venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # Mac/Linux


5. Run the Flask app
uvicorn main:app --reload

 
 6.Using the app

Open your browser and navigate to the front-end (open interface/index.html).

Upload a pre-recorded classroom video.

Wait for the app to process the video.

The results (detected behaviors) will be displayed in the interface.

📄 Notes

Always use your own Colab auth token.

Make sure the URL from Cell 3 is correctly placed in both main.py and Qwen_html_20250728_fu5r8u6yc.html.

Recommended to run everything in a virtual environment to avoid conflicts.

 Tech Stack

Python, Flask

YOLOv8, OpenCV

Jupyter Notebook

HTML/CSS/JavaScript
