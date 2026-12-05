# PrivacyLens AI — Digital Consent & DPDP Privacy Risk Auditor (Light Edition)

> **Tagline:** Understand what your apps access. Take control of your data.  
> **Track:** Track 3: AI for Accessibility, Trust and Safety (PS 3.2)

---

## 📌 Highlights
1. **Modern Light Theme**: Clean slate whites, indigo accents, glassmorphic card shadows, and mobile-friendly UI layout.
2. **Full Kannada & English Support**: Dynamic UI language switching covering navigation menus, forms, badges, analysis findings, and erasure drafts.
3. **DPDP Statutory Assessment**: Evaluates mobile privacy policies against India's **DPDP Act, 2023** and **DPDP Rules, 2025**.
4. **Deterministic Risk Score**: 0–100 weighted privacy score generated via reproducible Python algorithms.
5. **Mobile Deployment Ready**: Built-in responsive CSS grid supporting iOS Safari, Android Chrome, and Streamlit Community Cloud hosting.

---

## 🚀 Quickstart Guide

```bash
# Clone and navigate to project directory
cd PrivacyLens_AI_Hackathon

# Install dependencies
pip install -r requirements.txt

# Run local dashboard
streamlit run app.py

## Deployment (Streamlit Community Cloud)

1. Push this project folder to a GitHub repository.
2. Create a new app at Streamlit Community Cloud and select `app.py` as the entry point.
3. In App settings → Secrets, add:
   `GEMINI_API_KEY = "your_actual_key"`
4. Deploy. Never commit `.env` or `secrets.toml`.

## Risk decision popup

After a Moderate or High audit, the app displays a decision dialog with **Block / Don't use** and **Keep using** choices. This records the user's choice and gives device-setting guidance. A Streamlit web app cannot technically disable or uninstall another app on the phone.

## Important limitations

Risk scores are internal, indicative heuristics based only on user-supplied permissions and policy text. They are not statutory DPDP ratings, legal advice, proof of runtime app behaviour, or independent verification of contacts. Scanned PDFs require OCR before text can be analysed.
