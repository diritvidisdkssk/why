import requests

#base url = 'https://instagram.com/'

x = input('Enter username:')

headers = {
    'Accept-Encoding': 'gzip, deflate',
                'Accept-Language': 'en-US,en;q=0.8',
                'Connection': 'keep-alive',
                'Host': 'www.instagram.com',
                'Origin': 'https://www.instagram.com',
                'Referer': 'https://www.instagram.com/',
                'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
                'X-Instagram-AJAX': '1',
                'X-Requested-With': 'XMLHttpRequest', 
                "X-IG-App-ID": "936619743392459",
                'Accept': '*/*',
                'Accept-Encoding': 'gzip, deflate, br',
                'Accept-Language': 'en-US,en;q=0.9,ar;q=0.8',
}

cookies = {
    'csrftoken': 'eSdoojnaKqXlNPYQPjzix0kI6xkjIhJc',
    'sessionid': '65873754766%3AcflUiHqRR6C4Ra%3A5%3AAYhy7w7oKDaeC3EVv4yK2lNbzc2GZ5X5jl4s4jhYfg',
    'mid': 'ag8g_gAEAAH0twkC1GwQXTIUt6Fr',
    'ds_user_id': '65873754766',
}


r = requests.get (f'https://www.instagram.com/api/v1/users/web_profile_info/?username={x}', headers=headers, cookies=cookies, timeout=5).text

print(r)