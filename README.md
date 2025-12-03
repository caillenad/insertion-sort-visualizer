# Insertion Sort Visualizer

**Algorithm chosen:** Insertion Sort (sorting)
For this project, I chose Insertion Sort as my sorting algortihm. I picked it because it is one of the easiest algorithms to visualize step by step as each iteration clearly shows the “key” element being inserted into its correct position while earlier items shift to the right. So I thought this was perfect to chose since it makes the logic easy to follow for beginners and perfect for a teaching focused visualizer. Insertion sort also works naturally on small inputs, which is ideal for a Gradio GUI where users experiment with short lists.


## Demo screenshots / GIF
Screenshots and a short demo GIF as well as proof of testing are included in the `screenshots:demo gif/` folder in this repository.


## Problem Breakdown & Computational Thinking


**Decomposition** 

(breaking the problem into smaller parts):

1. Input handling: We take the user's text input (e.g., "3,1,4,2"). Something clean, where we validate it and then convert it into a list of integers.

2. Algorithm Logic: We implement insertion sort in a way that produces all intermediate steps (arrays after each comparison, shift, and insertion).

3. Visualization: We convert each intermediate array into a bar chart image using Matplotlib/Pillow. After that, we highlight the key index and comparison index so users understand the current action.

4. User interface: We build a simple Gradio UI that accepts input, runs the algorithm, and displays each step. As well as a slider that updates in real life time, giving you the possibility to see a specifique step. The UI also has a nice visualization and examples, making the use of the app very simple. Finally, the UI also handles errors (non numbers, too many elements >20, etc.)


**Pattern Recognition**:

Insertion sort repeatedly follows the same pattern. Move left to right, choosing one "key" value at a time. Comparing the key to earlier elements. And then as long as earlier elements are larger, shift them one position to the right. Then insert the key into the correct place.

This repeating cycle of compare->shift->insert is consistent for every element in the list, which makes it ideal for visual step by step images.


**Abstraction**:

To avoid overwhelming the user, I kept only the important visual details:

Shown to user:
- The list as a bar chart
- The current key element (highlighted)
- The comparaison index (highlighted)
- A short text description of the action (e.g., "Shifting 6 to the right").

Hidden/ignored details:
- Exact Python operations
- Memory references or internal mechanics
- Irrelevant debugging information

This makes the whole visualization real simple to use, clean and also educational.


**Algorithm Design** 

(Input → Processing → Output):

- Input: a single text field containing a list of integers (e.g., `3,1,4,1`) provided by the user.

- Processing: parse input into a list -> run insertion sort while recording each step -> convert each step into a rendered image.

- Output: A scrollable gallery of images showing every step. A final message "Sorting complete". And also errors shown if the user types invalid input. 

GUI considerations:
Gradio was chosen because it is simple, deployable on Hugging Face and it provides built in components for images and text.


**Flowchart**

![alt text](image.png) or you can see it in the folder as Flowchart.png


## Steps to run

1. Create a virtual environment and install requirements:

```bash 

python -m venv venv
source venv/bin/activate  #  <- Since I am using MacBook 
venv\Scripts\activate     #  <- For Windows use this one 

#The project uses more than just Gradio. Because I developed and previewed the visualization using VS Code, I needed additional libraries for rendering and image processing:

pip install -r requirements.txt

#Where my requirements.txt contains:
gradio
matplotlib
pillow
numpy

#Using VS Code to test the app locally meant I needed full rendering support for the bar-chart images. Matplotlib generates the graphs, Pillow handles the image objects, and NumPy supports arrays used inside the plotting functions. Gradio alone cannot generate charts, so these extra packages were required for proper visualization.

```

2. Run the app:

```bash

python3 app.py

#I have find that the newest version of python 3.14, doesn't work, but any version of python 3.12 does. So for this project I have specifically used python 3.12.7.

```

3. The Gradio app will print a local URL (e.g., `http://127.0.0.1:7860`) to open in your browser.


**Testing & Verification**

4. As a fourth step, to whom it may concern, if you would like, you can verify the entire project by running the automated test suite included in test_app.py, which checks all parsing rules, confirms that negative numbers, decimals, malformed lists, and overly long inputs are correctly rejected, ensures that the insertion sort generator produces accurate intermediate states, and validates that the final sorted output is correct. To run it, simply install the dependencies with:

```bash

pip install -r requirements.txt #then execute
python -m pytest -vv

```
and Pytest will automatically detect test_app.py and run every test in a controlled environment. If everything is functioning properly, all tests will pass with no failures, confirming that the slider updates correctly, the number of visualization steps matches the algorithm’s progress, and all edge cases behave exactly as expected, with additional reference screenshots provided in the screenshots:demo gifs/ directory.

You can find it as `test_app.py`. 


## Hugging Face link
https://huggingface.co/spaces/caillenad/insertion-sort-visualizer


## Author & Acknowledgments
This project was created to satisfy the CISC-121 final project requirements. It uses Matplotlib to generate step by step visualizations of the insertion sort algorithm, and Gradio to build the interactive web interface. Some of the design ideas were inspired by existing educational tools like VisuAlgo, which helped guide the structure of the visualization.


**VS CODE**

All development was done in VS Code, making use of its Python extensions, integrated terminal, and debugging tools. I used the editor to organize my project files, run the Gradio app locally, and quickly fix any issues highlighted by the linter. The environment also made it easy to install dependencies, run pytest, and manage the virtual environment directly inside the workspace.


**Errors I had to fix** 

I had to fix several input-validation errors, including blocking negative numbers, decimals, overly long lists, or invalid Python lists. These fixes ensured that the interface always shows clean error messages instead of crashing.

AI Disclaimer: I used ChatGPT Ai level 4 for parts of the code about the slider, but all code changes and debugging decisions were my own.
While building the app, I ran into an issue with the slider that shows each sorting step. Initially, the slider wouldn’t update dynamically to match the total number of steps in the insertion sort. To fix this, I had to carefully restructure how the total steps were calculated and ensure that the slider’s maximum value was set after generating all sorting steps. This debugging ensured that users can smoothly navigate through every step of the algorithm in the interface.


**Testing the code**

To make sure the program behaved correctly in all situations, I wrote automated tests using pytest. I tested valid inputs like comma separated values, space separated values, and Python style lists and I also tested invalid cases such as negatives, decimals, and lists longer than the allowed limit. Running the tests with pytest -vv made it easy to confirm that each function handled errors properly and that the sorting steps always followed the correct algorithm behavior. This helped ensure that the final Gradio app was stable and reliable.