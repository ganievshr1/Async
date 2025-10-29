from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Модель для входных данных (для POST-запросов)
class CalcInput(BaseModel):
    num1: float
    num2: float
    operation: str

# GET-запросы для простых операций
@app.get("/calculate/{operation}/{num1}/{num2}")
async def calculate(operation: str, num1: float, num2: float):
    if operation == "add":
        result = num1 + num2
    elif operation == "subtract":
        result = num1 - num2
    elif operation == "multiply":
        result = num1 * num2
    elif operation == "divide":
        if num2 == 0:
            return {"error": "Cannot divide by zero"}
        result = num1 / num2
    else:
        return {"error": "Invalid operation. Use: add, subtract, multiply, divide"}
    return {"result": result}

# POST-запрос для калькулятора (альтернативный способ передачи данных)
@app.post("/calculate")
async def calculate_post(data: CalcInput):
    num1, num2, operation = data.num1, data.num2, data.operation
    if operation == "add":
        result = num1 + num2
    elif operation == "subtract":
        result = num1 - num2
    elif operation == "multiply":
        result = num1 * num2
    elif operation == "divide":
        if num2 == 0:
            return {"error": "Cannot divide by zero"}
        result = num1 / num2
    else:
        return {"error": "Invalid operation"}
    return {"result": result}





