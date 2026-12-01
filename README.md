🚢 Titanic Survival Analysis & Prediction

An end-to-end Machine Learning project focused on analyzing passenger survival patterns from the Titanic disaster and developing predictive classification models using Python and Scikit-learn.

The project covers the complete machine learning pipeline, including data preprocessing, exploratory data analysis (EDA), feature engineering, model training, evaluation, and deployment. It also includes an interactive web application built with Streamlit that allows users to input passenger information and obtain survival predictions.

📌 Table of Contents
Project Overview
Objectives
Technologies Used
Dataset Description
Project Workflow
Exploratory Data Analysis
Feature Engineering
Machine Learning Models
Model Evaluation
Feature Importance
Streamlit Application
Project Structure
Installation and Setup
Future Improvements
Acknowledgements
🎯 Project Overview

The Titanic Survival Prediction project aims to identify the factors that influenced passenger survival during the Titanic disaster and build machine learning models capable of predicting whether a passenger survived.

Using the Titanic dataset from Kaggle, this project investigates relationships between passenger characteristics such as age, gender, passenger class, and family size and their survival outcomes.

Two classification algorithms, Logistic Regression and Random Forest, are implemented and evaluated to identify the better-performing model.

The final model is integrated into an interactive Streamlit application for real-time predictions based on user-provided passenger details.

🎯 Project Objectives
Understand and analyze the Titanic passenger dataset.
Perform data cleaning and preprocessing.
Identify survival patterns through exploratory data analysis.
Apply feature engineering to improve predictive performance.
Train and compare multiple classification algorithms.
Evaluate model performance using appropriate classification metrics.
Identify influential features using permutation importance.
Deploy the selected machine learning model through Streamlit.
🛠️ Technologies Used
Technology	Purpose
Python	Core programming language
Pandas	Data manipulation and analysis
NumPy	Numerical computations
Matplotlib	Data visualization
Seaborn	Statistical visualization
Scikit-learn	Machine learning and model evaluation
Streamlit	Interactive web application
Joblib	Model serialization and loading
Jupyter Notebook	Data analysis and experimentation
📊 Dataset Description

Dataset: Kaggle Titanic - Machine Learning from Disaster

The dataset contains passenger information, including demographic details, ticket information, family relationships, and survival status.

Important dataset features include:

Feature	Description
PassengerId	Unique passenger identifier
Survived	Survival status (0 = No, 1 = Yes)
Pclass	Passenger class (1st, 2nd, 3rd)
Name	Passenger name
Sex	Passenger gender
Age	Passenger age
SibSp	Number of siblings/spouses aboard
Parch	Number of parents/children aboard
Ticket	Ticket number
Fare	Passenger fare
Cabin	Cabin identification
Embarked	Port of embarkation

Target Variable: Survived

0 – Did not survive
1 – Survived
🔄 Project Workflow

The project follows a structured end-to-end machine learning workflow.

Data Loading and Exploration
Load the Titanic dataset using Pandas.
Examine dataset dimensions, data types, and statistical summaries.
Identify missing values and duplicate records.
Data Cleaning and Preprocessing
Handle missing values.
Remove unnecessary columns.
Encode categorical variables.
Prepare features for model training.
Exploratory Data Analysis (EDA)
Analyze survival distribution.
Investigate the relationship between survival and gender.
Explore survival patterns across passenger classes.
Examine age and fare distributions.
Visualize important relationships using Matplotlib and Seaborn.
Feature Engineering
Extract passenger titles from names.
Create family-related features.
Generate an IsAlone feature.
Transform relevant categorical variables.
Model Training
Split the dataset into training and testing sets.
Train Logistic Regression and Random Forest classifiers.
Model Evaluation
Compare model accuracy.
Evaluate classification performance.
Identify the best-performing model.
Feature Importance Analysis
Apply permutation importance.
Identify the features contributing most to model predictions.
Model Deployment
Save the trained model using Joblib.
Develop an interactive Streamlit application.
Enable users to generate survival predictions.
📈 Exploratory Data Analysis

Exploratory Data Analysis was performed to understand the passenger distribution and identify factors associated with survival.

Key areas investigated include:

Overall survival and non-survival distribution.
Survival rate based on gender.
Survival rate across passenger classes.
Age distribution among survivors and non-survivors.
Relationship between family size and survival.
Fare distribution and survival patterns.

Visualizations were created using Matplotlib and Seaborn to communicate the findings effectively.

⚙️ Feature Engineering

Feature engineering was performed to extract meaningful information from the existing dataset and improve model performance.

Important engineered features include:

Feature	Description
Title	Extracted passenger title from the Name column
IsAlone	Indicates whether a passenger was travelling alone
Family-related features	Represent passenger family relationships

These transformations help the model capture additional patterns that may influence survival predictions.

🤖 Machine Learning Models

Two supervised classification algorithms were implemented and evaluated.

1. Logistic Regression

Logistic Regression was used as a classification algorithm to estimate the probability of passenger survival.

It provides a relatively simple and interpretable baseline for binary classification problems.

2. Random Forest Classifier

Random Forest combines multiple decision trees to generate predictions.

It can capture nonlinear relationships and interactions between passenger features.

📊 Model Evaluation and Comparison

The models were evaluated using accuracy on the test dataset.

Machine Learning Model	Accuracy
Logistic Regression	84.36%
Random Forest	79.33%
Best Performing Model: Logistic Regression

Based on the reported test accuracy, Logistic Regression achieved the highest performance among the evaluated models.

It was therefore selected as the preferred model for the prediction application.

Note: Accuracy values represent the results obtained during this project's evaluation. Performance may vary depending on data preprocessing, feature selection, and train-test splitting.

🔍 Feature Importance Analysis

Permutation importance was used to identify the features that had the greatest influence on model performance.

The most influential features identified were:

Rank	Feature	Description
1	Title	Passenger title extracted from their name
2	Sex	Passenger gender
3	Age	Passenger age
4	Pclass	Passenger ticket class
5	IsAlone	Whether the passenger travelled alone

This analysis highlights the importance of demographic characteristics and passenger class in predicting survival.

🌐 Streamlit Application

An interactive web application was developed using Streamlit to make the trained machine learning model accessible through a simple user interface.

Users can enter passenger information and receive a predicted survival outcome.

Application Features:

Interactive passenger information input.
Integration with the trained Logistic Regression model.
Real-time survival prediction.
Prediction probability display.
Simple and user-friendly interface.

The application loads the saved model using Joblib and generates predictions based on the submitted passenger details.

📁 Project Structure
text
Titanic-Survival-Analysis/
│
├── data/
│   └── train.csv
│
├── notebooks/
│   └── titanic_analysis.ipynb
│
├── images/
│   └── visualization_outputs/
│
├── report/
│   └── titanic_model.pkl
│
├── app.py
├── requirements.txt
└── README.md

💻 Installation and Setup

Follow these instructions to run the project locally.

Prerequisites
Python 3.9 or later
pip package manager
Git
Step 1: Clone the Repository
bash
git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Navigate to the Project Directory
bash
cd Titanic-Survival-Analysis

Step 3: Create a Virtual Environment (Recommended)
bash
python -m venv venv


Activate the environment:

Windows:

bash
venv\Scripts\activate


macOS/Linux:

bash
source venv/bin/activate

Step 4: Install Dependencies
bash
pip install -r requirements.txt

Step 5: Run the Streamlit Application
bash
streamlit run app.py


The application will open in your default browser.

🚀 Future Improvements

Potential improvements to this project include:

Experimenting with additional classification algorithms such as Support Vector Machines, Decision Trees, and Gradient Boosting.
Applying hyperparameter tuning using GridSearchCV or RandomizedSearchCV.
Performing cross-validation for more reliable model evaluation.
Evaluating models using precision, recall, F1-score, and ROC-AUC.
Improving feature selection and preprocessing techniques.
Deploying the application using Streamlit Community Cloud.
Adding interactive data visualizations and model performance dashboards.
📚 Acknowledgements
Kaggle Titanic Competition for providing the dataset.
Scikit-learn Documentation for machine learning tools and resources.
Streamlit Documentation for application development resources.
The Python data science community for valuable learning resources.

👨‍💻 Author
   Sonali kumari


⭐ If you find this project useful, consider giving the repository a star!
