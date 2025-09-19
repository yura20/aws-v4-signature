import hashlib
import hmac
import datetime
import os
import json
from urllib.parse import urlparse

def parse_url(url):
    parsed = urlparse(url)
    host_parts = parsed.hostname.split(".")
    
    service = host_parts[0]
    region = host_parts[1]
    host = parsed.hostname
    path = parsed.path or "/"
    
    return region, service, host, path

def sign(key, msg):
    return hmac.new(key, msg.encode("utf-8"), hashlib.sha256).digest()

def get_signature_key(key, date_stamp, region_name, service_name):
    k_date = sign(("AWS4" + key).encode("utf-8"), date_stamp)
    k_region = sign(k_date, region_name)
    k_service = sign(k_region, service_name)
    k_signing = sign(k_service, "aws4_request")
    return k_signing

def hash_sha256(message):
    return hashlib.sha256(message.encode("utf-8")).hexdigest()

def create_string_to_sign(amz_date, credential_scope, canonical_request_hash):
    return f"AWS4-HMAC-SHA256\n{amz_date}\n{credential_scope}\n{canonical_request_hash}"

def generate_signature(ak, sk, url, amz_date):
    region, service, host, path = parse_url(url)
    # Step 1: Create canonical request
    method = "POST"
    canonical_uri = path
    canonical_querystring = ""
    canonical_headers = (
        f"content-type:application/json\n"
        f"host:{host}\n"
        f"x-amz-date:{amz_date}\n"
    )
    signed_headers = "content-type;host;x-amz-date"
    payload_hash = hash_sha256("")  # Empty body

    canonical_request = (
        f"{method}\n{canonical_uri}\n{canonical_querystring}\n"
        f"{canonical_headers}\n{signed_headers}\n{payload_hash}"
    )
    canonical_request_hash = hash_sha256(canonical_request)

    # Step 2: Create string to sign
    date_stamp = amz_date[:8]  # YYYYMMDD
    credential_scope = f"{date_stamp}/{region}/{service}/aws4_request"
    string_to_sign = create_string_to_sign(amz_date, credential_scope, canonical_request_hash)

    # Step 3: Create the signature
    signing_key = get_signature_key(sk, date_stamp, region, service)
    signature = hmac.new(signing_key, string_to_sign.encode("utf-8"), hashlib.sha256).hexdigest()

    return {
        "AccessKey": ak,
        "AmzDate": date_stamp,
        "Region": region,
        "ServiceName": service,
        "Signature": signature,
        "StringToSign": string_to_sign
    }

if __name__ == "__main__":
    # Input values
    ak = os.getenv("ACCESS_KEY")
    sk = os.getenv("SECRET_KEY")
    url = os.getenv("URL")

    # Current time
    amz_date = datetime.datetime.utcnow().strftime("%Y%m%dT%H%M%SZ")

    # Generate the signature and related data
    signature_data = generate_signature(ak, sk, url, amz_date)

    # Print output as JSON
    print(json.dumps(signature_data, indent=2))