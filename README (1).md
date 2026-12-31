::: {align="center"}
# Diabetes Prediction with Logistic Regression

`<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=38BDF8&center=true&vCenter=true&width=650&lines=Exploring+Data+with+Python;Learning+Machine+Learning;Logistic+Regression+Project" alt="Typing SVG" />`{=html}

`<br>`{=html}

`<img src="https://media.giphy.com/media/qgQUggAC3Pfv687qPC/giphy.gif" width="420" alt="Coding animation">`{=html}

`<br>`{=html}

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Machine%20Learning-F7931E?logo=scikitlearn&logoColor=white)
![Status](https://img.shields.io/badge/Project-Learning%20Project-success)
:::

------------------------------------------------------------------------

## About the Project

This project is a beginner-friendly machine learning project that uses
**Logistic Regression** to predict diabetes outcomes from medical
dataset features.

The main goal was to practice the basic machine learning workflow:
exploring a dataset, preparing the data, training a model, and
evaluating its performance.

> This project is for educational purposes only. It is not a medical
> diagnostic tool.

## Dataset

The dataset used in this project contains **392 rows** and **9
columns**:

-   8 input features
-   1 target column: `Outcome`

### Features

  Feature                      Description
  ---------------------------- ----------------------------
  `Pregnancies`                Number of pregnancies
  `Glucose`                    Glucose measurement
  `BloodPressure`              Blood pressure measurement
  `SkinThickness`              Skin thickness measurement
  `Insulin`                    Insulin measurement
  `BMI`                        Body mass index
  `DiabetesPedigreeFunction`   Diabetes pedigree function
  `Age`                        Age
  `Outcome`                    Target label (0 or 1)

## Technologies Used

-   **Python** --- Main programming language
-   **Pandas** --- Data loading and analysis
-   **NumPy** --- Numerical operations
-   **Matplotlib** --- Data visualization
-   **Seaborn** --- Statistical visualizations
-   **Scikit-learn** --- Model training and evaluation
-   **Jupyter Notebook** --- Experimentation and exploration

## Project Workflow

1.  Load the dataset with Pandas.
2.  Explore the data and review its statistical summary.
3.  Visualize selected features and their relationships.
4.  Separate input features (`X`) from the target (`y`).
5.  Split the data into training and testing sets.
6.  Train a Logistic Regression model.
7.  Make predictions on the test set.
8.  Evaluate the model using accuracy, confusion matrix, and
    classification report.

## Model

The project uses **Logistic Regression** from Scikit-learn.

``` python
from sklearn.linear_model import LogisticRegression

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

predictions = model.predict(X_test)
```

## Results

The model achieved an accuracy of approximately:

::: {align="center"}
# 77.78%

**Accuracy on the test set**
:::

### Confusion Matrix

``` text
[[45  7]
 [11 16]]
```

### Classification Report

  Class            Precision   Recall   F1-score   Support
  -------------- ----------- -------- ---------- ---------
  0                     0.80     0.87       0.83        52
  1                     0.70     0.59       0.64        27
  **Accuracy**                          **0.77**    **79**

These results are from one train/test split. Performance may change with
a different split or dataset.

## Getting Started

### 1. Clone the repository

``` bash
git clone https://github.com/sarina1920t-ux/Logistic-Regression.git
cd Logistic-Regression
```

### 2. Install the dependencies

``` bash
pip install -r requirements.txt
```

### 3. Run the Python file

``` bash
python diabetes.py
```

You can also open the Jupyter Notebook to explore the project step by
step.

## Project Structure

``` text
Logistic-Regression/
│
├── diabetes.py
├── diabetes.csv
├── Diabetes-1.ipynb
├── requirements.txt
└── README.md
```

*Make sure the filenames in this section match the files uploaded to the
repository.*

## What I Practiced

-   Loading and exploring CSV datasets
-   Understanding features and target labels
-   Splitting data into training and testing sets
-   Training a Logistic Regression model
-   Making predictions
-   Evaluating a classification model
-   Using Python's data science libraries

## Future Improvements

-   Try other classification algorithms.
-   Improve the evaluation process.
-   Compare model performance using additional metrics.
-   Add clearer visualizations.

## Disclaimer

This project is created for learning and experimentation. Its
predictions must not be used for medical decisions, diagnosis, or
treatment.

------------------------------------------------------------------------

::: {align="center"}
**Thanks for visiting!**

If you find this project useful, feel free to leave a ⭐.

Made with Python and curiosity.
:::
