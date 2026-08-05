# 🛒 E-Commerce Product Recommendation System

## Overview

This project is an Item-Based Collaborative Filtering Recommendation System developed using Python, Pandas, Scikit-learn and Streamlit.

The system analyzes customers' previous purchases and recommends products they are likely to buy next using Cosine Similarity.

The project was developed to address the challenge of irrelevant product recommendations commonly experienced by many e-commerce websites.

---

## Problem Statement

Many online stores display products that are not relevant to a customer's interests.

This project aims to improve the shopping experience by recommending products based on customers' purchase history.

---

## Objectives

- Clean and preprocess retail transaction data
- Build a customer-product interaction matrix
- Develop an Item-Based Collaborative Filtering recommendation engine
- Evaluate recommendation performance
- Build an interactive Streamlit web application

---

## Dataset

Online Retail Dataset

The dataset contains:

- Customer IDs
- Product descriptions
- Stock codes
- Invoice information
- Quantities
- Prices

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle
- Jupyter Notebook

---

## Machine Learning Technique

This project uses:

- Item-Based Collaborative Filtering
- Cosine Similarity

The recommender identifies products that are frequently purchased together and recommends similar items that the customer has not already purchased.

---

## Project Structure

```text
Ecommerce-Recommender/
│
├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   └── online_retail.csv
│
├── model/
│   ├── customer_product_matrix.pkl
│   ├── similarity_df.pkl
│   └── top_similar_products.pkl
│
├── notebooks/
│   └── Ecommerce_Recommender_System.ipynb
│
└── images/
```

---

## Results

Evaluation Metrics

- Customers Evaluated: 4248
- Hit Rate: 0.2272
- Precision@10: 0.0227
- Recall@10: 0.2272

---

## Features

- Select Customer ID
- View Previously Purchased Products
- Generate Product Recommendations
- Download Recommendations as CSV
- Responsive Streamlit Interface

---

## How to Run

Clone the repository

```bash
git clone <repository-link>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## Future Improvements

- Hybrid Recommendation System
- Content-Based Filtering
- Deep Learning Recommender
- Real-Time Recommendation API
- Product Search Recommendation
- Customer Segmentation

---

## Author

**Oyedoyin Ogunbowale**

Data Analyst | Aspiring Data Scientist

---

## License

This project is for educational and portfolio purposes.