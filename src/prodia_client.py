
from requests.adapters import HTTPAdapter, Retry
import os
import requests

PRODIA_TOKEN = os.getenv('PRODIA_TOKEN')
PRODIA_URL = 'https://inference.prodia.com/v2/job'

def _make_session():
    """Create a requests session with retry logic and auth header."""
    token = os.getenv('PRODIA_TOKEN')
    s = requests.Session()
    retries = Retry(allowed_methods=None, status_forcelist=Retry.RETRY_AFTER_STATUS_CODES)
    s.mount('http://', HTTPAdapter(max_retries=retries))
    s.mount('https://', HTTPAdapter(max_retries=retries))
    s.headers.update({'Authorization': f"Bearer {token}"})
    return s

def generate_image(prompt, width=1024, height=1024, steps=4,
                   job_type="inference.flux-fast.schnell.txt2img.v2",
                   output_path="output.jpg"):
    """
    Generate an image via the Prodia v2 API and save it to output_path.

    Returns:
        str: Path to saved image on success.
        None: On failure.
    """
    if not os.getenv('PRODIA_TOKEN'):
        print("ERROR: PRODIA_TOKEN is not set in environment variables.")
        return None

    session = _make_session()
    headers = {
        'Accept': "image/jpeg",
        'Content-Type': 'application/json',
    }
    job = {
        "type": job_type,
        "config": {
            "prompt": prompt,
            "width": width,
            "height": height,
            "steps": steps,
        }
    }

    res = session.post(PRODIA_URL, headers=headers, json=job)
    print(f"Request ID: {res.headers.get('x-request-id')}")
    print(f"Status: {res.status_code}")

    if res.status_code != 200:
        print(f"Prodia API error: {res.text}")
        return None

    with open(output_path, 'wb') as f:
        f.write(res.content)

    print(f"Output saved to {output_path}")
    return output_path


# ---------------------------------------------------------------------------
# Standalone test — only runs when this file is executed directly
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    result = generate_image("car ride")
    if result is None:
        import sys
        sys.exit(1)
