commnads : 

python -m venv env
env\Scripts\activate
pip install fastapi 
pip install "fastapi[standard]"
pip freeze > requirements.txt
fastapi dev ----> run code