# FastAPI /me Endpoint – Cat Facts Integration

A RESTful FastAPI endpoint that returns user profile info, a random cat fact from the **Cat Facts API**, and the current **UTC timestamp** (ISO 8601).

---

## Features

- Dynamic UTC timestamp (ISO 8601 format)
- Real-time cat fact fetched from `https://catfact.ninja/fact`
- Graceful error handling and proper HTTP status codes
- Environment variable configuration support
- Logging and optional CORS support
- Ready for deployment on AWS EC2

---

## Tech Stack

- **FastAPI**
- **HTTPX**
- **Python-dotenv**
- **Uvicorn**
- **Nginx (for reverse proxy)**
- **AWS EC2 (for hosting)**

---

## Environment Variables

Create a `.env` file with:

```env
USER_NAME=Mercy Abirhire
USER_EMAIL=mabirhire1@gmail.com
CATFACT_API_URL=https://catfact.ninja/fact
API_TIMEOUT=5.0

```
## Running Locally

# 1️ Clone the repo
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

# 2️ Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# 3️ Install dependencies
pip install -r requirements.txt

# 4️ Run the app
uvicorn main:app --reload

## Deploying on AWS EC2

Follow these summarized steps:

- Launch EC2 (Ubuntu 22.04)
- SSH into instance
- Install dependencies (git, python3, nginx)
- Clone repo, create .env, install packages
- Run uvicorn to test
- Setup Nginx reverse proxy
- Create systemd service to auto-start app

## Testing

Use curl or Postman:

curl -X GET http://127.0.0.1:8000/me


Expected output:

- Status: 200 OK

- JSON response with user, cat_fact, and timestamp

![Local Run ](img/image.png)

![Response](img/image1.png)

![AWS Deploy](img/image2.png)

## Link to Medium Handle

https://medium.com/@mabirhire1/once-you-upload-them-81e72054da9e

## Future Improvements

- Add pytest tests and mocks for Cat Facts API
- Implement rate limiting (e.g., slowapi)
- Add CI/CD workflow with GitHub Actions
