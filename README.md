# KYC Copilot

KYC Copilot is a Flask application that leverages Google's Gemini AI and Firestore to automate the review and analysis of ID cards for Know Your Customer (KYC) processes. It extracts key information from ID documents, performs risk analysis, and stores the results in a Firestore database.

## Features

- **ID Card Data Extraction**: Automatically extracts Full Name, Date of Birth, ID Expiry Date, and ID Number from uploaded ID card images.
- **Risk Analysis**:
    - Checks if the ID is expired.
    - Determines if the individual is clearly underage (under 18).
    - Identifies potential signs of alteration, fakeness, or blurriness in the ID.
- **AI-Powered**: Utilizes Google's Gemini AI for robust image analysis and data extraction.
- **Firestore Integration**: Stores all analysis results, including extracted data and risk assessments, in a Google Cloud Firestore database.
- **Scalable**: Built with Flask, making it suitable for deployment in cloud environments like Google Cloud Run or App Engine.

## Prerequisites

Before running this application, ensure you have the following:

- **Python 3.8+**
- **Google Cloud Project**: A Google Cloud project with billing enabled.
- **Google Cloud Firestore**: A Firestore database instance created in your Google Cloud project.
    - The database name should be `kyc-copilot`.
- **Google Cloud Storage**: A GCS bucket to store the ID card images.
- **Vertex AI API Enabled**: Ensure the Vertex AI API is enabled in your Google Cloud project.
- **Authentication**: Your environment should be authenticated to Google Cloud. This can be done via `gcloud auth application-default login` for local development or by attaching the service account to your compute instance in a cloud environment.

## Usage

Codelab that contains all the steps involved in using this project can be found [here](https://emmanuerl.github.io/custom-kyc-copilot/)

## Contributing

Contributions are welcome! Please feel free to open issues or submit pull requests.
