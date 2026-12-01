# SMS Spam Detection Using Machine Learning

## 1. Project Overview

SMS Spam Detection is a machine learning-based project developed to identify whether a text message is Spam or Ham (legitimate message). The main purpose of this project is to help users recognize unwanted and potentially misleading SMS messages.

The system uses Natural Language Processing (NLP) techniques and machine learning algorithms to analyze text messages and classify them automatically. A Streamlit web application provides a simple interface where users can enter an SMS message and receive an instant prediction.

## 2. Problem Statement

With the increasing use of mobile communication, people receive many unwanted promotional messages, fraudulent offers, and suspicious SMS notifications. Identifying these messages manually can be difficult and time-consuming.

This project addresses the problem by developing an automated machine learning system that classifies SMS messages into two categories: Spam and Ham.

## 3. Project Objectives

- To analyze and preprocess SMS text data.
- To convert text messages into numerical features using TF-IDF.
- To train and evaluate machine learning classification models.
- To identify an effective model for SMS spam detection.
- To develop an interactive web application using Streamlit.
- To deploy the application online for public access.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| NLTK | Natural Language Processing support |
| TF-IDF | Text feature extraction |
| SVM | SMS classification |
| Joblib | Saving and loading trained models |
| Streamlit | Web application development |
| Git and GitHub | Version control and collaboration |

## 5. Project Methodology

The project follows these major steps:

1. **Data Collection:** Obtain an SMS dataset containing Spam and Ham messages.
2. **Data Preprocessing:** Clean the messages by converting text to lowercase, replacing URLs and numbers, removing unnecessary special characters, and removing extra spaces.
3. **Feature Extraction:** Apply TF-IDF (Term Frequency-Inverse Document Frequency) to convert text messages into numerical features.
4. **Model Training:** Train machine learning classification algorithms using the processed dataset.
5. **Model Evaluation:** Compare model performance using evaluation metrics such as accuracy, precision, recall, and F1-score.
6. **Model Selection:** Select the best-performing model based on evaluation results.
7. **Application Development:** Integrate the trained model into a Streamlit web application.
8. **Deployment:** Deploy the application using Streamlit Community Cloud.

## 6. Machine Learning Model

The project uses Support Vector Machine (SVM) for SMS spam classification.

SVM is a supervised machine learning algorithm that identifies patterns in training data and separates different classes. In this project, it is used to distinguish between Spam and Ham messages.

TF-IDF is used to transform text messages into numerical representations before passing them to the trained model.

## 7. Application Features

- Simple and user-friendly interface.
- SMS message input field.
- Automatic text preprocessing.
- Spam and Ham classification.
- Instant prediction results.
- Empty-message validation.
- Online accessibility through Streamlit Community Cloud.

## 8. Project Structure

```text
SMS-Spam-Dataset/
│
├── data/
│
├── notebooks/
│
├── src/
│   └── preprocessing.py
│
├── app.py
├── 03_model_training.ipynb
├── tuned_svm_model.pkl
├── tfidf_vectorizer.pkl
├── best_model.joblib
├── metrics.csv
├── model evaluation and demonstration files
├── requirements.txt
└── README.md
```

Note: Additional model files, evaluation reports, and demonstration outputs are also included in the repository.

## 9. Installation and Setup

Follow these steps to run the project locally.

### Step 1: Clone the repository

```bash
git clone https://github.com/Binu2005/SMS-Spam-Dataset.git
```

### Step 2: Open the project directory

```bash
cd SMS-Spam-Dataset
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install the required dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Streamlit application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 10. Testing

The application was tested using different SMS messages to verify its classification functionality.

| Test Case | Input Example | Expected Category |
|---|---|---|
| Spam message | Congratulations! You have won a free prize. Call now! | Spam |
| Normal message | Hey, how are you? See you tomorrow. | Ham |
| Suspicious offer | You have won a special cash reward. Claim it now! | Spam |
| Normal conversation | Are you coming to the meeting today? | Ham |
| Empty input | No message entered | Warning message |

The application successfully displayed Spam and Ham predictions for the tested examples and displayed a warning when the input field was empty.

Note: Predictions depend on patterns learned from the training dataset and may not always be correct.

## 11. Model Evaluation

The project evaluates machine learning models using the following metrics:

- **Accuracy:** Measures the overall proportion of correct predictions.
- **Precision:** Measures how many messages predicted as Spam are actually Spam.
- **Recall:** Measures how many actual Spam messages are correctly identified.
- **F1-score:** Represents the balance between precision and recall.

The detailed evaluation results are available in the project's evaluation files and reports.

## 12. Live Application

The SMS Spam Detection application is deployed using Streamlit Community Cloud.

**Live Application:**  
https://sms-spam-dataset-mirejzfrbvugjwskghhksr.streamlit.app/

Users can access the application through the link, enter an SMS message, and view the predicted category.

## 13. Limitations

- The prediction depends on the quality and variety of the training dataset.
- Some unusual or misleading messages may be incorrectly classified.
- The model may not recognize new spam patterns that were not represented in the training data.
- The system is designed for SMS text classification and does not independently verify whether a sender or website is genuine.

## 14. Future Improvements

- Train the system using a larger and more diverse SMS dataset.
- Explore additional machine learning and deep learning algorithms.
- Improve text preprocessing and feature extraction techniques.
- Enhance the user interface and prediction explanations.
- Improve detection of newly emerging spam messages.

## 15. Conclusion

The SMS Spam Detection project demonstrates how machine learning and Natural Language Processing can be used to classify text messages automatically. By combining text preprocessing, TF-IDF feature extraction, and Support Vector Machine classification, the project provides a practical solution for distinguishing between Spam and Ham messages.

The Streamlit application makes the system easy to use, while online deployment allows users to access the application through a web browser.

Overall, this project provides practical experience in data preprocessing, machine learning, model evaluation, application development, GitHub collaboration, and deployment.
