import requests

def http_post(url, data=None, headers=None):
    return requests.post(url, data=data, headers=headers)

def http_get(url, headers=None):
    return requests.get(url, headers=headers)
