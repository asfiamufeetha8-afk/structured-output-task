import json
def validate_data(data):
    if not isinstance(data,dict):
        return False
    if set(data.keys())!={"name","age","course"}:
         return False
    if not isinstance(data["name"],str):
        return False
    if type(data["age"])!=int:
        return False
    if not isinstance(data["course"],str):
        return False
    if data["name"].strip()=="":
        return False
    return True
def main():
    while True:
        print("\n Enter JSON data:")
        user_input = input()
        try:
            data=json.loads(user_input)
            if validate_data(data):
                print("\nValid JSON Output:")
                print(json.dumps(data,indent=4))
                break
            else:
                print("Invalid data!Please try again.") 
        except json.JSONecodeError:
            print("Invalid JSON format!Please try again.")
main()
