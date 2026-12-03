from pydantic import BaseModel, EmailStr

class Person(BaseModel):
    name: str = 'Nitin'
    email: EmailStr

newPerson = {'email': 'nitn@test.com'}

person = Person(**newPerson)

print(person)
print(type(person))
print(dict(person))
print(person.model_dump_json())