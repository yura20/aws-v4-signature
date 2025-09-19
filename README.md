# API Signature POC

This proof of concept (POC) demonstrates how to generate an AWS Signature Version 4–style authorization signature for API requests.  
The script accepts a full API URL, automatically parses the **region**, **service**, and **path**, and generates a valid request signature.

## Features

- Parses **region**, **service**, and **path** directly from the provided API URL.
- Generates the canonical request, string to sign, and final signature.
- Outputs signature data as formatted JSON.

## Requirements

- Python 3.8+

## Setup

Clone the repository:

```bash
git clone https://github.com/yura20/aws-v4-signature.git
cd aws-v4-signature
```

## Usage

Run the script with your credentials and API URL passed as environment variables:

```bash
ACCESS_KEY=your_access_key \
SECRET_KEY=your_secret_key \
URL=https://api.eu-west-2.example.com/path \
python3 main.py
```

## Example Output
```bash
{
  "AccessKey": "your_access_key",
  "AmzDate": "20250919",
  "Region": "eu-west-2",
  "ServiceName": "api",
  "Signature": "1eb0c45447aad9084089bfcdbed8ec0db86b0bbfbea98a67d78bf6ee78188c30",
  "StringToSign": "AWS4-HMAC-SHA256\n20250919T140329Z\n20250919/eu-west-2/api/aws4_request\n975de2c3a6bbd1506db1b278ad5bd37b4d8e1abacbe2f122c9b4858118c21acb"
}
```

## Notes

Currently the script assumes:

- POST method

- Empty request body ("")

- Content-Type: application/json

If your request includes a body or query string parameters, you’ll need to extend the canonical request generation.