from google import genai

genai.configure(api_key="AIzaSyDARAyNlvGpbN9j2UhwsShOSlQoJR4oc4A")

client = genai.Client()

resp = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Hello, how are you?"
)

print(resp)

