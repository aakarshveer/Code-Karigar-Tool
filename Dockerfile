# Python ka patla-dubla version use karenge
FROM python:3.11-slim

# Kaam karne ki jagah set karo
WORKDIR /app

# Pehle sirf requirements copy karo (Caching ke liye smart move)
COPY requirements.txt .

# Libraries install karo
RUN pip install --no-cache-dir -r requirements.txt

# Ab baaki saara code copy karo
COPY . .

# Port kholo
EXPOSE 8000

# Engine start karo!
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]