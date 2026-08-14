# 🛒 E-Commerce Product Recommendation System

An interactive machine learning recommendation system that recommends relevant products to customers based on their previous purchase history.

The project uses **Item-Based Collaborative Filtering** and **Cosine Similarity**, with an interactive **Streamlit** web application for generating recommendations.

🔗 **Live Demo:** https://oyedoyin11-ecommerce-recommender.streamlit.app

🔗 **GitHub Repository:** https://github.com/Oyedoyin11/ecommerce-recommender

---

## 📌 Project Overview

Many e-commerce businesses struggle to show customers products that are relevant to their interests.

This project addresses that challenge by analyzing customers' previous purchases and recommending similar products they have not purchased before.

The system demonstrates an end-to-end machine learning workflow:

**Data Preparation → Exploratory Analysis → Recommendation Model → Evaluation → Streamlit Application → Deployment**

---

## 🎯 Problem Statement

When an online store displays irrelevant products, customers may have difficulty discovering products that match their interests.

A recommendation system can improve product discovery by using a customer's previous purchase behavior to suggest relevant products.

This project develops a product recommendation system that uses historical retail transaction data to generate personalized product recommendations.

---

## 🎯 Project Objectives

- Clean and preprocess retail transaction data
- Analyze customer purchasing behavior
- Build a customer-product interaction matrix
- Develop an Item-Based Collaborative Filtering recommendation system
- Calculate product similarity using Cosine Similarity
- Generate personalized product recommendations
- Evaluate recommendation performance
- Build an interactive Streamlit application
- Deploy the application online

---

## 📊 Dataset

The project uses the **Online Retail Dataset**, which contains transaction information from a retail business.

The dataset includes information such as:

- Customer IDs
- Product descriptions
- Stock codes
- Invoice numbers
- Quantities
- Unit prices
- Transaction information

The original dataset is approximately 43 MB and is therefore **not stored in this GitHub repository**.

---

## 🤖 Recommendation Approach

The system uses **Item-Based Collaborative Filtering**.

Instead of directly comparing customers, the system identifies relationships between products based on customers' purchasing behavior.

### How it works

1. Customer purchase history is collected.
2. A customer-product interaction matrix is created.
3. Product relationships are calculated using Cosine Similarity.
4. Similar products are identified for products previously purchased by a customer.
5. Products the customer has already purchased are excluded.
6. The remaining products are ranked according to their similarity scores.
7. The highest-ranked products are presented as recommendations.

### Cosine Similarity

Cosine Similarity measures the similarity between two product vectors based on the angle between them.

A higher similarity score indicates that two products have more similar purchasing patterns.

---

## 📈 Model Evaluation

The recommendation system was evaluated using a Top-10 recommendation approach.

| Metric | Result |
|---|---:|
| Customers Evaluated | 4,248 |
| Successful Hits | 965 |
| Hit Rate | 22.72% |
| Precision@10 | 2.27% |
| Recall@10 | 22.72% |

### Interpretation

The system successfully generated at least one relevant recommendation for approximately **22.72% of the evaluated customers**.

The relatively low Precision@10 indicates that there is room for improvement in ranking the most relevant products within the top 10 recommendations.

This provides a useful baseline for future improvements such as hybrid recommendation methods and content-based filtering.

---

## 🖥️ Streamlit Application

The project includes an interactive Streamlit application where users can:

- Select a customer
- View previously purchased products
- Generate personalized recommendations
- View similarity scores
- Download recommendations as a CSV file
- Open the downloaded CSV file in spreadsheet applications such as Microsoft Excel

### Application Screenshots

#### 🏠 Application Home Page

![Application Home Page](images/app_home.png)

#### 🛍️ Products and Recommendations

![Products and Recommendations](images/products_recommendations1.png)

#### ⭐ Recommendation Results

![Recommendation Results](images/products_recommendations2.png)

#### 📥 Download Recommendations

![Download Recommendations](images/recommendations_excel_download.png)

---

## 🛠️ Technologies Used

- **Python**
- **Pandas**
- **NumPy**
- **Scikit-learn**
- **Streamlit**
- **Jupyter Notebook**
- **Pickle**
- **Git**
- **GitHub**

---

## 📁 Project Structure

```text
ecommerce-recommender/
│
├── .gitignore
├── README.md
├── app.py
├── requirements.txt
│
├── model/
│   ├── customer_purchases.pkl
│   └── top_similar_products.pkl
│
├── notebooks/
│   └── e-commerce_recommender.ipynb
│
└── images/
    ├── app_home.png
    ├── products_recommendations1.png
    ├── products_recommendations2.png
    └── recommendations_excel_download.png