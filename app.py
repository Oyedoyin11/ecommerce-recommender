import streamlit as st
import pandas as pd
import pickle

# -------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------
st.set_page_config(
    page_title="E-Commerce Product Recommendation System",
    page_icon="🛒",
    layout="wide"
)

# -------------------------------------------------
# TITLE
# -------------------------------------------------
st.title("🛒 E-Commerce Product Recommendation System")

st.markdown("""
This application recommends products to customers based on their previous purchases using
**Item-Based Collaborative Filtering** and **Cosine Similarity**.
""")

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
st.sidebar.title("About This Project")

st.sidebar.markdown("""
### 📌 Project

**E-Commerce Product Recommendation System**

### 🔍 Recommendation Technique

Item-Based Collaborative Filtering

### 🛠 Libraries Used

- Python
- Pandas
- Scikit-learn
- Streamlit

### 👨‍💻 Developed By

Oyedoyin Ogunbowale
""")

# -------------------------------------------------
# LOAD MODELS
# -------------------------------------------------
@st.cache_resource
def load_models():

    with open("model/top_similar_products.pkl", "rb") as f:
        top_similar_products = pickle.load(f)

    with open("model/customer_purchases.pkl", "rb") as f:
        customer_purchases = pickle.load(f)

    return top_similar_products, customer_purchases

top_similar_products, customer_purchases = load_models()

# -------------------------------------------------
# RECOMMENDATION FUNCTION
# -------------------------------------------------
def recommend_products(customer_id, n_recommendations=10):

    purchased = customer_purchases[customer_id]
    scores = {}

    for product in purchased:

        if product not in top_similar_products:
            continue

        similar_products = top_similar_products[product]

        for similar_product, similarity_score in similar_products.items():

            if similar_product in purchased:
                continue

            scores[similar_product] = (
                scores.get(similar_product, 0)
                + similarity_score
            )

    recommendations = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )[:n_recommendations]

    return purchased, recommendations


# -------------------------------------------------
# CUSTOMER SELECTION
# -------------------------------------------------
st.subheader("Select Customer")

customer_ids = sorted(customer_purchases.keys())

selected_customer = st.selectbox(
    "Customer ID",
    customer_ids
)

# -------------------------------------------------
# BUTTON
# -------------------------------------------------
if st.button("Generate Recommendations"):

    with st.spinner("Finding the best recommendations..."):

        purchased, recommendations = recommend_products(
            selected_customer
        )

    st.success("Recommendations generated successfully!")

    col1, col2 = st.columns(2)

    # ---------------------------------------------
    # PURCHASED PRODUCTS
    # ---------------------------------------------
    with col1:

        st.subheader("🛍️ Products Already Purchased")

        purchased_df = pd.DataFrame(
            purchased,
            columns=["Purchased Products"]
        )

        st.dataframe(
            purchased_df,
            use_container_width=True,
            height=450
        )

    # ---------------------------------------------
    # RECOMMENDED PRODUCTS
    # ---------------------------------------------
    with col2:

        st.subheader("⭐ Recommended Products")

        recommendation_df = pd.DataFrame(
            recommendations,
            columns=["Product", "Similarity Score"]
        )

        recommendation_df["Similarity Score"] = (
            recommendation_df["Similarity Score"]
            .round(3)
        )

        st.dataframe(
            recommendation_df,
            use_container_width=True,
            height=450
        )

        csv = recommendation_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="📥 Download Recommendations",
            data=csv,
            file_name=f"recommendations_{selected_customer}.csv",
            mime="text/csv"
        )

# -------------------------------------------------
# FOOTER
# -------------------------------------------------
st.markdown("---")

st.caption(
    "Built with ❤️ using Python, Pandas, Scikit-learn and Streamlit"
)