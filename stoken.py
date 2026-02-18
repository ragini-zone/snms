from itsdangerous import URLSafeTimedSerializer
secret_key='jai@111'
def endata(data):
    serializer=URLSafeTimedSerializer(secret_key)
    return serializer.dumps(data,salt='jai@999')
    
def dndata(data):
    serializer=URLSafeTimedSerializer(secret_key)
    return serializer.loads(data,salt='jai@999')    