HAND GESTURE CONTROL SYSTEM - VERSION 1 (V1)

========================================
PART 1: FOR MAC USERS
========================================

STEP 1: Download Project
- Download ZIP from GitHub
- Extract the folder

Files you will see:
- main.py (IMPORTANT)
- .gitignore (ignore)
- .DS_Store (ignore)

STEP 2: Open Terminal
- Open Terminal
- Type: cd 
- Drag and drop the extracted folder into Terminal
- Press Enter

STEP 3: Check Python
python3 --version

Required:
Python 3.10 or 3.11

STEP 4: Create Virtual Environment
python3.11 -m venv venv
source venv/bin/activate

STEP 5: Install Libraries
pip install opencv-python mediapipe==0.10.9 numpy

STEP 6: Run Program
python main.py

OUTPUT:
- Webcam opens
- Hand detected
- 21 points visible

EXIT:
Press 'q' OR Ctrl + C

RUN AGAIN:
source venv/bin/activate
python main.py


========================================
PART 2: FOR WINDOWS USERS
========================================

STEP 1: Download Project
- Download ZIP
- Extract folder

Files:
- main.py (IMPORTANT)
- .gitignore (ignore)
- .DS_Store (ignore)

STEP 2: Open Command Prompt
cd path\to\your\folder
Example:
cd Downloads\hand-gesture-project

STEP 3: Check Python
python --version

STEP 4: Create Virtual Environment
python -m venv venv
venv\Scripts\activate

STEP 5: Install Libraries
pip install opencv-python mediapipe==0.10.9 numpy

STEP 6: Run Program
python main.py

OUTPUT:
- Webcam opens
- Hand detected
- 21 points visible

EXIT:
Press 'q' OR Ctrl + C

RUN AGAIN:
venv\Scripts\activate
python main.py


========================================
COMMON ERRORS
========================================

1. mediapipe error:
pip install mediapipe==0.10.9

2. camera not opening (Mac):
Enable camera permissions

3. module not found:
pip install opencv-python mediapipe numpy

========================================
NOTE
========================================

- Only main.py is needed to run project
- Ignore .DS_Store and .gitignore
- This is Version 1 means main.py file
-  (only detection, no control)

Author: Gaurav Maddela
