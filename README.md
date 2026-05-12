markdown
# Comprehensive API for Exploring Freelancer Business Activities in Abu Dhabi

## Introduction
This API enables users to access and interact with the Freelancer Business Activities Dataset of Abu Dhabi. It provides endpoints for fetching and filtering data based on various criteria, like activity category and language.

## Features
- Retrieve freelancer business activities by category or language.
- Supports both English and Arabic languages.
- Provides data in a structured, easy-to-use JSON format.

## Installation

1. Clone the repository:
   bash
   git clone https://github.com/your-repo/freelancer-api.git
   

2. Navigate to the project directory:
   bash
   cd freelancer-api
   

3. Install dependencies:
   bash
   pip install flask pandas openpyxl
   

4. Place the dataset file `DL06-Freelance-Activities-ADRA-OD-010-AFR.xlsx` in the project directory.

5. Run the application:
   bash
   python app.py
   

## API Endpoints

### 1. Get Freelancer Activities
**Endpoint:** `/api/freelancer_activities`

**Method:** GET

**Query Parameters:**
- `category` (optional): Filter activities by category.
- `lang` (optional): Specify the language (`en` for English, `ar` for Arabic). Default is `en`.

**Response:** Returns a list of freelancer activities.

**Example Request:**
http
GET http://127.0.0.1:5000/api/freelancer_activities?category=sports&lang=ar


**Example Response:**

[
  {"Activity ID": "001", "Arabic Name": "خدمات رياضية"},
  {"Activity ID": "002", "Arabic Name": "استشارات الطهي"}
]


## Contributing
We welcome contributions! Please feel free to submit a pull request or open an issue.

## Support
For any questions or concerns, please contact us at:
- Email: open.data@added.abudhabi.ae
- Phone: +971-2-XXXXXXX

## License
This project is licensed under the MIT License.
