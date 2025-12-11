from google.genai import Client

client = Client(api_key="AIzaSyDUWG1nmVpZ8uH_4okuj-zOeC_74zTn1iA")

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Say hello!"
)

print(response.text)



