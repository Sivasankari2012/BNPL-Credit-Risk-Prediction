**💳 BNPL Credit Risk Prediction System**

**##Live Demo 
[Try the BNPL Credit Risk Prediction System](https://sivasankari2012-bnpl-credit-risk-prediction-app-yfq1pf.streamlit.app/)**

**📌 About the Project**

**An end-to-end FinTech Machine Learning project designed to assess customer credit risk and predict loan approval using customer financial and credit-related information.**


**The project combines Machine Learning + Streamlit to provide an interactive credit-risk prediction application.**

** Skills Demonstrated**
**- Python**
**- Pandas**
**- NumPy**
**- Scikit-learn**
**- Machine Learning**
**- Data Preprocessing**
**- Classification**
**- Model Evaluation**
**- Streamlit**


**📊 Dataset**
**Credit Risk Dataset from Kaggle :https://www.kaggle.com/datasets/laotse/credit-risk-dataset/data**

##  Introduction
Buy Now Pay Later services are becoming very popular. This means people can buy things and pay for them later.. It can be hard for the companies that lend the money to know if the person will pay them back.
To help with this problem I made a system that uses machine learning to predict if someone will be able to pay back a loan. The system looks at information about the person and the loan. Then it makes a prediction about the credit risk. I used Python and some other tools to make this system.
## The Problem and Project Objective
It can be hard to figure out if someone is a risk for a loan. Especially if they do not have a lot of credit history. The companies that give out these loans need a way to quickly and easily decide who to lend money to.
Machine learning can help with this. It looks at data and finds patterns. Then it uses those patterns to make predictions about people. The main objective of this project was to build a machine learning-based system that predicts the credit risk of BNPL customers based on their financial and personal information, with an easy-to-use interface for entering customer and loan details and receiving a prediction.
# Dataset and Features
The project uses customer and loan-related features that can influence credit risk, including age, income, home ownership, employment length, loan intent, loan grade, loan amount, interest rate, loan-to-income percentage, previous default history, and credit history length. These features provide information about an applicant's financial situation and borrowing history.
## Data Preprocessing
Before training the model, the data was prepared through preprocessing steps: examining the dataset, handling categorical variables, feature encoding, and splitting the data into training and testing sets. Proper preprocessing matters because machine learning models require structured numerical input to identify useful patterns.
## Model and Performance
XGBoost was used as the primary model because it is a powerful gradient-boosting algorithm that performs well on structured, tabular datasets. The trained model was saved using Joblib as `loan_model.pkl`, allowing it to be loaded by the Streamlit application without retraining each time.
## Building the Streamlit Application
After training the model, I developed an interactive web application using Streamlit. Users enter information such as age, income, employment length, home ownership, loan amount, interest rate, loan intent, loan grade, credit history, and previous default information. The application then sends this data to the trained model and displays the predicted credit-risk result — making the project more practical than a model that only runs inside a notebook.
## Deployment
The application was deployed using Streamlit Community Cloud, connected to a public GitHub repository containing the main project files: `app.py`, `loan_model.pkl`, `requirements.txt`, `README.md`, and `.gitattributes`. This deployment allows the project to be demonstrated through a web browser.
# Technologies Used
Python, Pandas, NumPy, Scikit-learn, XGBoost, Joblib, Streamlit, Git/GitHub, and Streamlit Community Cloud for deployment.
## What I Learned
This project helped me build practical skills across several areas of Machine Learning :Data Preprocessing, Feature Engineering , Model Evaluation (Importance of evaluating a model using accuracy and ROC_AUC rather than relying only on a single performance), Machine Learning Deployment.
## Future Improvements
Future versions could include explainable AI for individual predictions, more advanced feature engineering, additional models, better handling of class imbalance, model monitoring, fairness and bias evaluation, real-time transaction and repayment data, database integration, authentication and role-based access, and production-level cloud infrastructure.
## Conclusion
The BNPL Credit Risk Prediction System demonstrates how machine learning can be applied to a practical FinTech problem. From data preprocessing and model training to Streamlit development, GitHub management, and cloud deployment, the project provided hands-on experience across the complete ML workflow.
I look forward to extending this project with more advanced machine learning techniques and building additional real-world AI and FinTech applications.

**📁 Project Structure**

**BNPL\_Project/**

**├── app.py**

**├── loan\_model.pkl**

**├── credit\_risk\_dataset.csv**

**├── requirements.txt**

**└── README.md**

**FinTech | Machine Learning | Python | Data Science**

