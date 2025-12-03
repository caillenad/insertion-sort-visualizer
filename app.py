"""
Insertion Sort Visualizer - app.py
Gradio app to step through insertion sort and show each step as an image.
Includes automatic slider maximum = total number of steps.
"""

import ast, io, os, math, re
from typing import List, Tuple
import matplotlib.pyplot as plt
import numpy as np
import gradio as gr
from PIL import Image

# ------------------ Algorithm implementation ------------------
def insertion_sort_steps(arr: List[int]):
    """Generator yielding (array_state, i, j, description) at each step.
    array_state is a copy of the array at that moment.
    i is the outer loop index (element being inserted), j is the inner index used for comparison (-1 if none).
    description is a short human-readable description of the step.
    """
    a = arr.copy()
    n = len(a)
    yield a.copy(), 0, -1, "Start"
    for i in range(1, n):
        key = a[i]
        j = i - 1
        yield a.copy(), i, j, f"Consider element {key} at index {i}"
        while j >= 0 and a[j] > key:
            a[j+1] = a[j]
            yield a.copy(), i, j, f"Shift {a[j]} right (j={j})"
            j -= 1
        a[j+1] = key
        yield a.copy(), i, j, f"Inserted {key} at position {j+1}"
    yield a.copy(), n, -1, "Sorted - finished"

# ------------------ Visualization helper ------------------
def draw_bars(arr: List[int], i:int, j:int, desc:str, size=(600,200)):
    """Return a PIL Image showing the array as vertical bars. Highlights indices i and j."""
    import matplotlib.pyplot as plt
    from io import BytesIO
    fig, ax = plt.subplots(figsize=(6,2))
    ax.bar(range(len(arr)), arr, align='center')
    ax.set_xticks(range(len(arr)))
    if 0 <= i < len(arr):
        ax.patches[i].set_edgecolor('red')
        ax.patches[i].set_linewidth(2)
    if 0 <= j < len(arr):
        ax.patches[j].set_edgecolor('orange')
        ax.patches[j].set_linewidth(2)
    ax.set_ylim(0, max(arr)+max(1, int(max(arr)*0.1)))
    ax.set_title(desc)
    plt.tight_layout()
    buf = BytesIO()
    fig.savefig(buf, format='png')
    plt.close(fig)
    buf.seek(0)
    return Image.open(buf)

# ------------------ Input parsing ------------------
def parse_array(text: str):
    """Parse user list:
       - Consecutive commas/spaces
       - Non-integer
       - Decimals
       - Scientific notation
       - Max 20 elements, positive only
    """
    try:
        raw = text.strip()

        # Check for consecutive commas
        if re.search(r",\s*,", raw):
            raise gr.Error("Too many commas entered consecutively")

        # Check for consecutive spaces
        if re.search(r"\s\s+", raw):
            raise gr.Error("Too many spaces entered consecutively")

        # Python literal list/tuple: [1,2,3] or (1,2,3) or (7,) or (7)
        if raw.startswith("[") or raw.startswith("("):
            try:
                arr = ast.literal_eval(raw)

                # Convert tuple → list
                if isinstance(arr, tuple):
                    arr = list(arr)

                # Allow (3) → treat as [3]
                if isinstance(arr, int):
                    arr = [arr]

                # Must be a list now
                if not isinstance(arr, list):
                    raise ValueError

            except:
                raise gr.Error("Improper format. Use comma or space separated values like:\n3,1,4,1 or 3 1 4 1")

        else:
            # Reject trailing comma, ex: "3,1,2," → invalid
            if raw.endswith(","):
                raise gr.Error("List cannot end with a comma.")

            # Only commas or spaces allowed as delimiters
            if "," in raw:
                parts = [p.strip() for p in raw.split(",") if p.strip() != ""]
            else:
                parts = [p for p in raw.split() if p != ""]

            if len(parts) == 0:
                raise gr.Error("No value entered. Please enter a list of integers")

            # Detect invalid numbers
            for p in parts:
                if re.match(r"^\s*$", p):
                    raise gr.Error("Empty value detected. Please remove extra spaces/commas")
                if not p.lstrip("+-").isdigit():
                    # Check if decimal
                    if re.match(r"^[+-]?\d+\.\d+$", p):
                        raise gr.Error(f"Decimal detected ({p}). Please enter integers only")
                    # Check if scientific notation
                    if re.match(r"^[+-]?\d+(\.\d+)?[eE][+-]?\d+$", p):
                        raise gr.Error(f"Scientific notation detected ({p}). Please enter integers only")
                    raise gr.Error(f"You entered a non-integer value ({p}). Please remove")

            arr = [int(p) for p in parts]

        # Max 20 numbers
        if len(arr) > 20:
            raise gr.Error("Too many elements (max 20). Keep it small for visualization.")

        # No negative integers
        for x in arr:
            if x < 0:
                raise gr.Error("Please enter positive numbers only.")

        return arr

    except gr.Error:
        raise
    except Exception as e:
        raise gr.Error(f"Couldn't parse array: {e}")

# ------------------ Gradio interface functions ------------------
def run_full_visualization(arr_text: str):
    """Return list of images (as PIL) representing the full step sequence and slider update."""
    arr = parse_array(arr_text)
    steps = list(insertion_sort_steps(arr))
    images = [draw_bars(state, i, j, desc) for state, i, j, desc in steps]

    # ---- Updates slider max value automatically  ----
    slider_update = gr.update(value=0, maximum=len(steps)-1)
    return images, slider_update

def run_stepwise(arr_text: str, step_index: int):
    """Return a single step image, textual info for given step index and slider_update.
    slider_update = gr.update(maximum = total_steps-1)"""
    arr = parse_array(arr_text)
    steps = list(insertion_sort_steps(arr))
    total = len(steps)
    if len(steps) == 0:
        raise gr.Error("No steps generated")
    # clamp index
    step_index = max(0, min(step_index, total - 1))
    state, i, j, desc = steps[step_index]
    img = draw_bars(state, i, j, desc)
    info = f"Step {step_index+1}/{total} — {desc}\nArray: {state}"

    slider_update = gr.update(value=step_index, maximum=total-1)
    return img, info, slider_update

# ------------------ Build Gradio UI ------------------
with gr.Blocks() as demo:
    gr.Markdown(
    "## Insertion Sort Visualizer\n"
    "Enter a list of integers (e.g. `3,1,4,1`) and run once the full visualization. "
    "After that, the slider will update and you can type/slide the slider to visualize any step number."
)
    with gr.Row():
        arr_input = gr.Textbox(value="5,2,4,6,1,3", label="Array (comma or space separated)")
        run_btn = gr.Button("Run Full Visualization")

    with gr.Row():
        gallery = gr.Gallery(label="All steps (click to enlarge)", columns=4)

    # ---- Outputs gallery and slider ----
    step_index = gr.Slider(minimum=0, maximum=1, value=0, step=1, label="Step index (0-based)")

    run_btn.click(
        fn=run_full_visualization,
        inputs=arr_input,
        outputs=[gallery, step_index]
    )

    arr_input.change(
        fn=lambda x: (gr.update(), gr.update()),
        inputs=[arr_input],
        outputs=[gallery, step_index]
    )

    gr.Markdown("### Step-by-step mode")
    with gr.Row():
        step_btn = gr.Button("Show Step")
    with gr.Row():
        step_img = gr.Image(type="pil", label="Step image")
        step_text = gr.Textbox(label="Step info", lines=8.6) 

    step_btn.click(fn=run_stepwise, inputs=[arr_input, step_index], outputs=[step_img, step_text, step_index])

if __name__ == '__main__':
    demo.launch()
