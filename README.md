# CNN Color Inference Project

CNN-based grayscale-to-color image inference project for a Machine Learning course.

## Project Overview

The goal of this project is to investigate the use of Convolutional Neural Networks (CNNs) to automatically colorize grayscale portrait images.

The project uses the FFHQ portrait dataset. Given a grayscale image as input, a CNN attempts to reconstruct its original RGB color representation. Different loss functions and model configurations are investigated to evaluate their effects on colorization quality.

## Dataset

This project uses the **FFHQ (Flickr-Faces-HQ) portrait dataset**, consisting of high-quality color photographs of human faces.

- Images contain human portraits.
- Original images have a resolution of 1024 × 1024 pixels.
- Images are resized to 128 × 128 pixels for model training.
- Images are converted to grayscale for CNN input.
- Original RGB images are retained as the training targets.

### Downloading the Dataset

To download the dataset automatically, execute:

```bash
jupyter nbconvert --to notebook --execute downloadData.ipynb
```

Alternatively, download the dataset manually and extract its contents into the `ffhq_portraits/` directory.

## Running the Project

The primary notebook for this project is:

**`projectMSE+del+SSIM.ipynb`**

This notebook contains the complete workflow for preprocessing the dataset, constructing CNN architectures, training models, and evaluating their colorization performance.

### Execution

The project supports two execution modes: **training a new model** or **loading a previously trained Keras model**.

#### 1. Initial setup

1. Clone or download the repository.
2. Install the required Python dependencies.
3. Download and extract the FFHQ dataset into the `ffhq_portraits/` directory, if it is not already present.
4. Open `projectMSE+del+SSIM.ipynb` in Jupyter Notebook or JupyterLab.

The main notebook also imports functionality from several supporting notebooks:

- `getData.ipynb`
- `displayData.ipynb`
- `greyscale.ipynb`
- `myCNN.ipynb`
- `myCNNskip.ipynb`
- `metrics.ipynb`

Keep these files in their expected locations relative to the main notebook.

#### 2. Configure execution mode

At the beginning of the notebook, configure the `LOADING` variable:

```python
LOADING = False
```

- **`False` — Train a new model:** The notebook constructs the CNN, trains it using the FFHQ dataset, and saves the resulting model as `model_0.keras`.
- **`True` — Load an existing model:** The notebook loads `model_0.keras` and skips model construction and training. The loaded model is then used to generate predictions on the test dataset.

When loading a model, ensure that the corresponding `.keras` file is located in the project directory.

#### 3. Execute the notebook

Execute the notebook cells sequentially.

Alternatively, execute the notebook from the command line:

```bash
jupyter nbconvert --to notebook --execute "projectMSE+del+SSIM.ipynb"
```

#### 4. Results

After execution, the notebook generates predictions for the test dataset and displays example comparisons between the grayscale inputs, predicted color images, and ground-truth images.

When training a new model, the notebook also displays training metrics and metric-over-time graphs. These training-history results are only available when training is performed during the current execution.

**Note:** Training time depends on the number of epochs, model architecture, dataset size, and available hardware. Loading a previously trained model avoids the initial training process, although generating predictions and evaluating the results still requires computational resources.

## Project Workflow

The notebook follows this general workflow:

1. **Data loading:** Load portrait images from the FFHQ dataset.
2. **Preprocessing:** Resize images and normalize pixel values.
3. **Grayscale conversion:** Convert RGB images into grayscale inputs while retaining the original RGB images as targets.
4. **Dataset splitting:** Divide the data into training and testing sets. A portion of the training data is subsequently reserved for validation.
5. **CNN construction:** Build an encoder-decoder CNN architecture with skip connections.
6. **Model training:** Train the CNN using a combination of different loss functions.
7. **Prediction:** Generate RGB predictions from previously unseen grayscale test images.
8. **Evaluation:** Compare model performance using quantitative metrics and visual inspection.

## Loss Functions

The project investigates three loss functions:

- **Mean Squared Error (MSE):** Measures the average squared difference between predicted and ground-truth RGB pixel values.
- **Delta E (CIE76):** Measures perceptual color differences between predicted and ground-truth images in CIELAB color space.
- **Structural Similarity Index (SSIM):** Measures structural similarity between predicted and ground-truth images.

Different combinations and weightings of these losses are evaluated to investigate their influence on colorization quality.

For example, the current model configuration uses the following weighted combination:

- MSE: 0.4
- Delta E: 0.4
- SSIM loss: 0.2

## Model Evaluation

Models are evaluated using quantitative metrics, including:

- Mean Absolute Error (MAE)
- Delta E
- Structural Similarity Index (SSIM)
- Training and validation loss

Visual comparisons are also generated to examine the grayscale input, predicted color image, and original RGB ground truth.