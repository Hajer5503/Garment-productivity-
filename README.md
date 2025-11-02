👚 Garment Productivity Prediction
A machine learning solution for predicting real-time employee productivity in the garment manufacturing industry. This project leverages ensemble boosting techniques to help factory managers anticipate production bottlenecks, optimize resource allocation, and improve overall efficiency.

🎯 Business Problem
In the competitive garment industry, even small inefficiencies can lead to significant financial losses. A major challenge for factory managers is the gap between targeted and actual productivity. This project aims to bridge that gap by building a predictive model that forecasts team productivity based on operational data, enabling proactive decision-making.

Key Stakeholders: Factory Managers, Production Planners, Operations Heads.

🚀 Solution
This project delivers a robust regression model that predicts the actual_productivity of manufacturing teams. By analyzing various factors, the model provides insights that help:

Anticipate bottlenecks before they cause delays.

Optimize team composition and workload distribution.

Minimize idle time and make informed decisions about overtime.

Improve resource allocation to meet production targets consistently.

📊 Dataset & Features
The model is trained on historical data from a garment manufacturing facility.

Source: Kaggle: Garments Worker Productivity Dataset

Context: The dataset includes records of various manufacturing teams, capturing factors that influence their daily productivity.

Key Feature Categories:

Workload: targeted_productivity

Team Composition: number_of_workers, department

Time Factors: day, quarter, day_of_the_week

Operational Metrics: idle_time, idle_men, overtime, no_of_style_change

🗂️ Repository Structure

garment-productivity-prediction/
│
├── 📁 data/
│   ├── raw_data.csv                           # Original raw dataset
│   └── final_productivity_clean_data.csv      # Cleaned and processed dataset
│
├── 📁 notebooks/
│   ├── 01_data_cleaning.ipynb                 # Data preprocessing & feature engineering
│   ├── 02_Exploratory_Data_Analysis_(EDA).ipynb  # Data visualization & insights
│
├── 📁 models/
│   ├── xgboost          
│   ├── catboost      
│   └── adaboost      
│
├── 📁 docs/
│   └── Productivity Prediction Business understanding.pdf  # Project context & goals
│
├── 📁 src/
│   ├── data_preprocessing.py                  # Data cleaning functions
│   ├── feature_engineering.py                 # Feature creation utilities
│   └── model_training.py                      # Model training pipeline
│
├── requirements.txt                           # Project dependencies
├── config.yaml                               # Configuration parameters
└── README.md                                 # Project documentation

🧪 Methodology
The project follows a standard machine learning workflow:

Data Cleaning & Engineering: Handled missing values, treated outliers (Winsorization), and created new features like no_of_active_workers.

Exploratory Data Analysis (EDA): Analyzed feature distributions, correlations, and relationships with the target variable to guide feature selection.

Modeling & Tuning: Implemented and rigorously tuned three ensemble boosting algorithms:

XGBoost

CatBoost

AdaBoost

Evaluation: Models were evaluated using R² Score and Root Mean Squared Error (RMSE) on a held-out test set.

📈 Key Results & Performance
After comprehensive training and hyperparameter tuning, the models performed as follows:

Model	R² Score (Test Set)	RMSE (Test Set)	Overfitting Assessment
CatBoost	0.71	0.08	Excellent Generalization
XGBoost	    0.5	    0.11	Good Generalization
AdaBoost	0.47	0.12	Minimal Overfitting
🏆 Conclusion
The Cat Boost model was selected as the final model due to its superior performance and robustness. It explains over 71% of the variance in productivity scores with the lowest error.

Key Insights from Feature Importance:

targeted_productivity was the most significant predictor.

Team-specific factors (department, team) played a notable role.

💡 Business Impact
Deploying this model can lead to:

Reduced gap between target and actual productivity.

Data-driven team and task allocation.

Proactive identification of teams at risk of underperforming.

Overall increase in factory throughput and profitability.
