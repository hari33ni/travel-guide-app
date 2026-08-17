import pandas as pd

data = {
    "id": [1, 2, 3],
    "name": ["Pavan", "Ravi", "Sita"],
    "email": ["pavan@gmail.com", "ravi@gmail.com", "sita@gmail.com"],
    "password": ["1234", "abcd", "pass@123"]
}

df = pd.DataFrame(data)

print(df)