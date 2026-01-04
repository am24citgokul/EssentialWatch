# EssentialWatch - Inventory Intelligence Platform

**"EssentialWatch is an AI-driven inventory intelligence system that predicts and visualizes essential-goods shortages before they occur."**

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://essentialwatch.streamlit.app)

> **⚠️ PROTOTYPE DEMO DEPLOYMENT**
> 
> "This is a prototype demo deployment. Role-based access is implemented at the application level. Production deployment will be on a private server."

## 🚀 Live Demo
Access the live application here: **[Link will differ based on your deployment]**

### 🔐 Demo Credentials
Use the following credentials to access the different roles in this prototype:

| Role | Username / Access | Password / PIN |
|Data|--- | --- |
| **Public Dashboard** | No Login Required | N/A |
| **Shopkeeper Panel** | `shop1` | `password123` |
| **Authority Insights**| PIN Access | `1234` |

## 🛠️ Deployment Instructions (Streamlit Cloud)

This repository is optimized for **Streamlit Community Cloud**.

1.  **Fork/Clone** this repository to GitHub.
2.  Login to **share.streamlit.io**.
3.  Click **"New App"**.
4.  Select your repository, branch (`main`), and set the Main file path to `app.py`.
5.  Click **Deploy**.

## 💻 Local Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd EssentialWatch

# Install dependencies (Python 3.10 recommended)
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

## 🏗️ Project Architecture
*   **Frontend**: Streamlit (Python)
*   **Visualizations**: Plotly
*   **Data Source**: Synthetic Data Engine (Snowflake-ready)