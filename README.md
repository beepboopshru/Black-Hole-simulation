# Black Hole Simulation

A real-time, physically-inspired simulation of a Schwarzschild black hole with an accretion disk and gravitational lensing, built with Python and OpenGL.

![Black Hole Simulation](https://via.placeholder.com/800x600?text=Black+Hole+Simulation+Screenshot)
*(Replace this link with an actual screenshot of your simulation)*

## Features

*   **Gravitational Lensing**: Simulates the bending of light around the black hole using a custom GLSL ray-marching fragment shader.
*   **Accretion Disk**: Procedurally generated accretion disk with:
    *   **Differential Rotation**: Inner parts rotate faster than outer parts (Keplerian flow).
    *   **Doppler Beaming**: Relativistic brightening of the approaching side and dimming of the receding side.
    *   **Redshift/Blueshift**: Color shifting based on velocity relative to the observer.
*   **Star Field**: Procedural background stars that are gravitationally lensed by the black hole.
*   **Interactive Controls**: Move the camera and adjust the Schwarzschild radius in real-time.

## Tech Stack

*   **Python**: Core logic and window management.
*   **Pygame**: Window creation and input handling.
*   **ModernGL**: High-performance OpenGL bindings for Python.
*   **GLSL**: Fragment shaders for the heavy lifting (ray marching, physics, rendering).
*   **NumPy**: Data handling.

## Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/beepboopshru/Black-Hole-simulation.git
    cd Black-Hole-simulation
    ```

2.  **Install dependencies**:
    ```bash
    pip install pygame moderngl numpy
    ```

## Usage

Run the simulation:

```bash
python simulation.py
```

### Controls

*   **W / S**: Move Forward / Backward
*   **A / D**: Move Left / Right
*   **Space / Shift**: Move Up / Down
*   **+ / -**: Increase / Decrease Schwarzschild Radius (Black Hole Size)
*   **ESC**: Quit

## How It Works

The simulation uses a **Ray Marching** technique in the fragment shader. For every pixel on the screen, a ray is cast into the scene. The ray's path is iteratively stepped forward, and at each step, its direction is bent towards the black hole to simulate gravity.

*   If the ray hits the **Event Horizon**, the pixel is black.
*   If the ray hits the **Accretion Disk**, the color is sampled from a procedural texture, with relativistic effects applied.
*   If the ray escapes to infinity, it hits the **Star Field**.

## License

MIT License
