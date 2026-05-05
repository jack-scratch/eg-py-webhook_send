import requests
import json

webhook_url = 'https://webhook.site/7f230c75-3d6f-43cb-a79b-d35051f902ce'

data = {
    'asdf': 'asdf',
    'hjkl': 'hjkl'
}

r = requests.post(webhook_url, data = json.dumps(data), headers = {
    'content-type': 'application/json'
})

def main():
    pass

if __name__ == '__main__':
    main()
