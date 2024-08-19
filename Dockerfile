FROM python:3.10.6
COPY ./requirements.txt .
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
RUN pip3 install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cu117
#COPY ./app/api/server.py .
COPY ./app/stack ./app/stack
COPY ./app/api ./app/api
RUN python -c "import nltk; nltk.download('punkt')"
CMD [ "python", "./app/api/server.py"]

