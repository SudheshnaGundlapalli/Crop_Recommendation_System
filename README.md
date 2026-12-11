## Crop Recommendation System

## 1. Project Introduction
The Crop Recommendation System is a Machine Learning-based application that recommends the most suitable crop based on soil nutrients and environmental conditions.
The system uses input parameters such as Nitrogen, Phosphorus, Potassium, Temperature, Humidity, Soil pH, and Rainfall to predict a suitable crop.
The application is developed using Python and Streamlit.

## 3. Project Objectives
- To recommend suitable crops based on soil and weather conditions.
- To apply Machine Learning classification algorithms.
- To compare the performance of different algorithms.
- To develop a simple and user-friendly web application.
  
## 3. Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Jupyter Notebook
- VS Code

## 4.Machine Learning Algorithms
Two classification algorithms are used:
1. Decision Tree Classifier
2. Random Forest Classifier
3. KNN algorithm
4. Logistic Regression
   
These algorithms are trained and evaluated, and the better-performing model is saved using Pickle for use in the Streamlit application.

## 5. Input Parameters
The application accepts seven input parameters:
- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature (°C)
- Humidity (%)
- Soil pH
- Rainfall (mm)

## 6. Project Structure

Crop_Recommendation_System/
- app.py
- Crop_recommendation.csv
- crop_recommendation.ipynb
- model.pkl
- requirements.txt
- README.md

## 7. Installation and Execution

- Step 1: Clone the repository
-  git clone https://github.com/Sudheshna955/Crop_Recommendation_System.git
- Step 2: Open the project folder
-  cd Crop_Recommendation_System
- Step 3: Create a virtual environment
-  python3 -m venv venv
- Step 4: Activate the environment
-  source venv/bin/activate
- Step 5: Install dependencies
-   pip install -r requirements.txt
- Step 6: Run the application
-  streamlit run app.py

The application will open in your web browser.

## 8. Application
Enter the soil and environmental details and click the **Recommend Crop** button to get the predicted crop.

## 9. Author
Gundlapalli Sudheshna - Developed as a Machine Learning project using Python and Streamlit.
