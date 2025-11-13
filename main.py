from pydantic import BaseModel

class SystemUser(BaseModel):
    id: int
    username: str
    email: str
    password: str
    surname: str
    name: str
    is_active: bool
    address: dict
    contacts: list

user = SystemUser(id=451, username="Tentarik", email="mensh08@gmail.com", password="qwerty13",
                  surname="Menshikov", name="Artem", is_active=True, address={"city":"Kramatorsk", "street":"Dvorcova"},
                  contacts=["+380502920988", "+380505210570"])
json_data = user.model_dump_json(indent=4)
with open("system_user.json", "w") as file:
    file.write(json_data)

with open("system_user.json", "r") as file:
    user2 = file.read()
print(user2)