from pyngrok import ngrok

ngrok.set_auth_token("api_key")

public_url = ngrok.connect(8501)

print(public_url)